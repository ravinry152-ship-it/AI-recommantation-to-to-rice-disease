from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate ,login 
# ===========User  Crate acc=============
@api_view(['POST'])
def register (request) :
    if request.method == 'POST' :
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        
        if not username or not email or not password :
            return Response(
                {'error' : 'not​ email, password and username are required'},
                status= status.HTTP_400_BAD_REQUEST
            )
        try :
           user = User.objects.create_user(username=username , email=email ,password=password,)
           return Response({
            "message": "Account created successfully",
            'username' : user.username,
            'email' : user.email,
            'user_id' : user.id,
           }, status=status.HTTP_201_CREATED)
        except Exception as e :
            return Response(
                {
                    'error' :str(e)
                },
                status=status.HTTP_400_BAD_REQUEST
            )
#==========================User login acc====================
@api_view(['POST'])
def login_api(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response(
            {'error': 'Email and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Authenticate via email → get username first
    try:
        user_obj = User.objects.get(email=email)
        user = authenticate(username=user_obj.username, password=password)
    except User.DoesNotExist:
        user = None

    if user is not None:
        login(request, user)
        return Response({
            "message": "Login successful",
            'username': user.username,
            'email': user.email,
            'user_id': user.id,
        }, status=status.HTTP_200_OK)
    else:
        return Response(
            {'error': 'Invalid email or password'},
            status=status.HTTP_401_UNAUTHORIZED
        )


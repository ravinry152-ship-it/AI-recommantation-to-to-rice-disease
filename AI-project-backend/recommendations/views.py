from rest_framework import status
from rest_framework.response import Response
from . models import RiceDisease
from rice_images.serializers import RiceDiseaseSerializer
from rest_framework.views import APIView
from django.http import Http404
class Recommend(APIView) :
    def get( self , request) :
        riceDisease = RiceDisease.objects.all()
        serializers = RiceDiseaseSerializer(riceDisease, many= True )
        return Response(serializers.data , status=status.HTTP_200_OK)
    def post(self ,request) :
        serializer = RiceDiseaseSerializer(data = request.data)
        if serializer.is_valid() :
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors ,status=status.HTTP_400_BAD_REQUEST)
    
class Recommend_datil(APIView) :
    def get_object(self , pk) :
        try :
            return RiceDisease.objects.get(pk=pk)
        except RiceDisease.DoesNotExist :
            raise Http404
        
    def get(self ,request , pk) :
         riceDisease = self.get_object(pk)
         serializer= RiceDiseaseSerializer( riceDisease)
         return Response(serializer.data , status=status.HTTP_200_OK)
    def put(self , request  , pk) :
        riceDisease = self.get_object(pk)
        serializer = RiceDiseaseSerializer(riceDisease, data=request.data)
        if serializer.is_valid() :
            serializer.save()
            return Response(data=serializer.data , status=status.HTTP_200_OK)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self , request , pk ) :
         riceDisease = self.get_object(pk)
         riceDisease.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)
    
'''
from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # បើជា Admin គឺឱ្យមានសិទ្ធិទាំងអស់
        if request.user.is_staff:
            return True
        # បើមិនមែន Admin ទេ គឺទាល់តែម្ចាស់ទិន្នន័យ (owner) ទើបមានសិទ្ធិ
        return obj.owner == request.user

        class RecommendList(generics.ListCreateAPIView):
    serializer_class = RiceDiseaseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # បើជា Admin ឱ្យមើលឃើញទិន្នន័យជំងឺស្រូវទាំងអស់
        if user.is_staff:
            return RiceDisease.objects.all()
        # បើជា User ធម្មតា ឱ្យឃើញតែទិន្នន័យដែលខ្លួនឯងបាន Post ប៉ុណ្ណោះ
        return RiceDisease.objects.filter(owner=user)
'''


        




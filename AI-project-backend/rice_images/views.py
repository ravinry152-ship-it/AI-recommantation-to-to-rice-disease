from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import AnalysisHistory
from .serializers import AnalysisHistorySerializer

@api_view(['GET', 'POST'])
def uploadimage(request):
    # ===== GET all histories =====
    if request.method == 'GET':
        histories = AnalysisHistory.objects.all()
        serializer = AnalysisHistorySerializer(histories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # ===== POST upload image =====
    if request.method == 'POST':
        #សម្រាប់ទាញFile image ពេលuser upload
        image = request.FILES.get('image')
        if not image:
            return Response({'error': 'No image uploaded'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = AnalysisHistorySerializer(data={'image': image})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

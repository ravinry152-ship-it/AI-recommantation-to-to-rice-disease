from rest_framework import serializers
from .models import AnalysisHistory
from recommendations.models import RiceDisease

class AnalysisHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisHistory
        fields = ['image']

class RiceDiseaseSerializer(serializers.ModelSerializer) :
    class Meta :
        model = RiceDisease
        fields = "__all__"

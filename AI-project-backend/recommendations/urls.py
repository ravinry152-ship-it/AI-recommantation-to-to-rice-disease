from django.urls import path
from .views import Recommend ,  Recommend_datil

urlpatterns = [
    path('recommend/', Recommend.as_view(), name='recommend'),
    path('recommend/<int:pk>/',  Recommend_datil.as_view(), name= ' recommend_datil')
]

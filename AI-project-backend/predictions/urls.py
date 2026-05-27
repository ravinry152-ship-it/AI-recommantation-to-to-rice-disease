from django.urls import path
from . import views

urlpatterns = [
   path('send-order/', views.send_order),
]

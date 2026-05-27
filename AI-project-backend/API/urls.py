from django.urls import path
from .import views

urlpatterns = [
    path('register/',views.register ,name='register'),
    path('login/' ,views.login_api ,name='login_api'),

]
from django.urls import path
from .views import signup_view  
urlpatterns = [
    path('signup_view', signup_view, name='signup_view'),
]
from django.urls import path

from login.views import getlogin



urlpatterns = [

    path('login1/',getlogin)
]
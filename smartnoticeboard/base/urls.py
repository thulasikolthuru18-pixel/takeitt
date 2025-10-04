from django.urls import path

from base.views import getbase



urlpatterns = [

    path('base1/',getbase)
]
from django.urls import path

from upload.views import getupload



urlpatterns = [

    path('upload1/',getupload)
]
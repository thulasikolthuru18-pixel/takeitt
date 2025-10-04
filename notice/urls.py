from django.urls import path

from notice.views import getnotice



urlpatterns = [

    path('notice1/',getnotice)
]
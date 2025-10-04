from django.shortcuts import render

# Create your views here.

def getupload(request):
    return render(request,'upload/addgetupload_notice.html')
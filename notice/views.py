from django.shortcuts import render

# Create your views here.

def getnotice(request):
    return render(request, 'notice/addgetnotice_list.html')

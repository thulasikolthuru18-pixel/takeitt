from django.shortcuts import render

# Create your views here.

def getlogin(request):
    return render(request, 'login/addgetlogin.html')

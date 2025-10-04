from django.shortcuts import render

# Create your views here.

def getbase(request):
    return render(request, 'base/addgetbase.html')

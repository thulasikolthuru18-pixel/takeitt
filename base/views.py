from django.shortcuts import render


def getbase(request):
    return render(request, 'base/addgetbase.html')

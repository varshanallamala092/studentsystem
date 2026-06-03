from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'templates/student/index.html')
def home(request):
    return HttpResponse("Here is our django class going on")

from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def ay(request):
    return HttpResponse('salom')
def al(request):
    return HttpResponse('hello')
def ak(request):
    return HttpResponse('hay bro')
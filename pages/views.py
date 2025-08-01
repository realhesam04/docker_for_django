from django.shortcuts import render
from django.shortcuts import HttpResponse


def home_page_view(request):
    return HttpResponse('Home Page')

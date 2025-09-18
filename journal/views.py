from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
# from django.contrib.auth import logout
# from django.http import HttpResponseRedirect
# from django.urls import reverse


def index(request):
    return render(request, "journal/index.html")


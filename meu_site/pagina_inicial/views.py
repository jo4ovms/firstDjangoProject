from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Bem-vindo à página inicial!</h1>")

def contato(request):
    return HttpResponse("<h1>Email:</h1><p>Email: jo4ovms@gmail.com</p>")
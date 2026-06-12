from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def test_page(request):
    return render(request, 'test.html')
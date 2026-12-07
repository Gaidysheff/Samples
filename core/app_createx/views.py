from django.shortcuts import render


def index(request):
    data = {"title": "Createx"}
    return render(request, "app_createx/index.html", data)

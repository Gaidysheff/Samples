from django.shortcuts import render


def index(request):
    data = {"title": "Finsweet"}
    return render(request, "app_finsweet/index.html", data)

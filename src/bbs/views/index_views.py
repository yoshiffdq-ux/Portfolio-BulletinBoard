#index.html TOPページへ移動するページ

from django.shortcuts import render

def index(request):
    return render(request, "bbs/index.html")
    
# ナビゲーションバー

from django.shortcuts import render
from django.http import JsonResponse

def get_session(request):
    return JsonResponse({
        "user_id": request.session.get("user_id"),
        "user_name": request.session.get("user_name")
    })


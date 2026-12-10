from django.shortcuts import render, redirect
from bbs.models import Reply, Thread, User

# スレッド・レス一覧表示
def reply_post(request):
    return render(request, "bbs/reply.html")
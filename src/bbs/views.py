from django.shortcuts import render
from .models import Thread


# テスト用遷移ページ
def test(request):
    return render(request, "bbs/test.html")


# ログイン画面
def login(request):
    return render(request, "bbs/login.html")


# ログインエラーダイアログ
def login_error(request):
    return render(request, "bbs/dialogs/login_error.html")


# ログアウト確認ダイアログ
def logout_confirm(request):
    return render(request, "bbs/dialogs/logout_confirm.html")

def thread(request):

    # ログインユーザー名（ダミーデータ）
    login_user_name = "ポチ"

    # スレッド情報（ダミーデータ）
    threads = [
        {
            "thread_id": "00000002-0000-4000-8000-000000000001",
            "title": "Python勉強会",
            "user": {
                "name": "ポチ"
            },
            "created_dtm": "2026/12/05 09:00"
        },
        {
            "thread_id": "00000002-0000-4000-8000-000000000002",
            "title": "Django勉強会",
            "user": {
                "name": "タマ"
            },
            "created_dtm": "2026/12/04 09:00"
        },
        {
            "thread_id": "00000002-0000-4000-8000-000000000004",
            "title": "今日の天気",
            "user": {
                "name": "ポチ"
            },
            "created_dtm": "2026/12/02 09:00"
        }
    ]

    # 画面に渡すデータ
    context = {
        "login_user_name": login_user_name,
        "threads": threads,
    }

    return render(request, "bbs/thread.html", context)

# スレッド投稿画面
def thread_post(request):
    return render(request, "bbs/thread_post.html")


# スレッド投稿確認ダイアログ
def thread_post_confirm(request):
    return render(request, "bbs/dialogs/thread_post_confirm.html")


# スレッド投稿エラーダイアログ
def thread_post_error(request):
    return render(request, "bbs/dialogs/thread_post_error.html")


# レス一覧画面
def reply(request):
    return render(request, "bbs/reply.html")


# レス投稿確認ダイアログ
def reply_post_confirm(request):
    return render(request, "bbs/dialogs/reply_post_confirm.html")


# レス投稿エラーダイアログ
def reply_post_error(request):
    return render(request, "bbs/dialogs/reply_post_error.html")
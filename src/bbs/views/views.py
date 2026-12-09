from django.shortcuts import render
from ..models import Thread


# テスト用遷移ページ
def test(request):
    return render(request, "bbs/test.html")


# ログイン画面
def login(request):
    return render(request, "bbs/login.html")


# ログインエラーダイアログ
def login_error(request):
    context={"error_message": "ログインできませんでした。 ID・パスワードをご確認ください。"}
    return render(request, "bbs/dialogs/login_error.html", context)


# ログアウト確認ダイアログ
def logout_confirm(request):
    context={"error_message": "ログアウトしますか？"}
    return render(request, "bbs/dialogs/logout_confirm.html", context)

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

# スレッド削除確認ダイアログ
def thread_delete_confirm(request):
    context={"error_message": "スレッドを削除しますか？"}
    return render(request, "bbs/dialogs/thread_delete_confirm.html", context)


# スレッド投稿エラーダイアログ
def thread_post(request):
    return render(request, "bbs/dialogs/thread_post.html")



# スレッド投稿エラーダイアログ
def thread_post_error(request):
    return render(request, "bbs/dialogs/thread_post_error.html")


# レス一覧画面
def reply(request):
    return render(request, "bbs/reply.html")


# レス削除確認ダイアログ
def reply_delete_confirm(request):
    context={"error_message": "レスを削除しますか？"}
    return render(request, "bbs/dialogs/reply_delete_confirm.html", context)


# レス投稿エラーダイアログ
def reply_post_error(request):
    context={"error_message": "レスの投稿に失敗しました。"}
    return render(request, "bbs/dialogs/reply_post_error.html", context)
from django.shortcuts import render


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


# スレッド閲覧画面
def thread(request):
    return render(request, "bbs/thread.html")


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
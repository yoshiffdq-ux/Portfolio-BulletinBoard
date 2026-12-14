from django.shortcuts import render


# テスト用遷移ページ
def test(request):
    return render(request, "bbs/test.html")


# ログインエラーダイアログ
def login_error(request):
    context = {"error_message": "ログインできませんでした。 ID・パスワードをご確認ください。"}
    return render(request, "bbs/dialogs/login_error.html", context)


# ログアウト確認ダイアログ
def logout_confirm(request):
    context = {"error_message": "ログアウトしますか？"}
    return render(request, "bbs/dialogs/logout_confirm.html", context)


# スレッド削除確認ダイアログ
def thread_delete_confirm(request):
    context = {"error_message": "スレッドを削除しますか？"}
    return render(request, "bbs/dialogs/thread_delete_confirm.html", context)

# スレッド投稿確認ダイアログ（入れ子で書く場合は削除してください。）
def thread_post_confirm(request):
    context = {"error_message" : "この内容でよろしいですか？"}
    return render(request, "bbs/dialogs/thread_post_confirm.html", context)

# スレッド投稿エラーダイアログ
def thread_post_error(request):
    context = {"error_message" : "入力内容が不正です。"}
    return render(request, "bbs/dialogs/thread_post_error.html", context)


# レス削除確認ダイアログ
def reply_delete_confirm(request):
    context = {"error_message": "レスを削除しますか？"}
    return render(request, "bbs/dialogs/reply_delete_confirm.html", context)


# レス投稿エラーダイアログ
def reply_post_error(request):
    context = {"error_message": "レスの投稿に失敗しました。"}
    return render(request, "bbs/dialogs/reply_post_error.html", context)
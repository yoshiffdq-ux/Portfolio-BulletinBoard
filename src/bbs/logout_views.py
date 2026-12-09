# ログアウト時はスレッド閲覧にリダイレクトさせるので機能のインポート
from django.shortcuts import render, redirect

def logout(request):

    # POSTメソッドで来たかの確認
    if request.method == "POST":

        # Session情報を破棄
        request.session.flush()

        # スレッド閲覧画面にリダイレクト
        return redirect("thread.html")

    #getメソッドの場合は元の画面に戻る
    return render(request, "logout_confirm.html")
    
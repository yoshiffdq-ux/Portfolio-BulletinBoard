from django.shortcuts import render, redirect
from ..models import User


# Httpリクエストを引数に取る関数の定義
def login(request):

    # POSTメソッドでのリクエストかな？
    if request.method == "POST":

        # リクエストパラメータを各変数に代入
        user_id = (request.POST.get("id") or "").strip()
        password = request.POST.get("pass") or ""

        # Userモデルを使用してDBからユーザーを検索
        user = User.objects.filter(

            # 入力された情報と一致するユーザーの検索
            user_id=user_id,
            password_hash=password,
            is_deleted=False

        # .firstで検索結果の最初の1ヒットを取得
        ).first()

        # もしuserがヒットすれば
        if user:
            # セッションキーの再生成
            request.session.cycle_key()
            # セッションにログイン情報を保持
            request.session["user_id"] = user.user_id
            request.session["user_name"] = user.name

            # スレッド閲覧画面へ遷移
            return redirect("thread")

        # ヒットしなければエラーメッセージを返す
        return render(request, "bbs/login.html", {
            "error": "IDまたはパスワードが違います",
        })

    # GETリクエストで来た場合はlogin.htmlを返す
    return render(request, "bbs/login.html")
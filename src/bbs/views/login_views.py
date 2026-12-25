from django.shortcuts import render, redirect
from ..models import User
from ..forms_in.login_form_in import LoginFormIn
from ..forms_out.login_form_out import LoginFormOut
from ..beans.session_bean import SessionBean
from ..beans.user_bean import UserBean
from ..beans.error_bean import ErrorBean


# Httpリクエストを引数に取る関数の定義
def login(request):
         
    # LoginFormOutの初期化
    login_form_out = LoginFormOut(
        user_name = "",
        session = SessionBean(user=UserBean(name=""), exists=False),
        error = ErrorBean(message="", exists=False)
    )

    # POSTメソッドでのリクエストかな？
    if request.method == "POST":
        login_form_in = LoginFormIn(request.POST)

        if login_form_in.is_valid():
            # リクエストパラメータを各変数に代入
            user_id = login_form_in.cleaned_data["user_id"]
            password = login_form_in.cleaned_data["password"]

            # ユーザー検索処理　Userモデルを使用してDBからユーザーを検索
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

            # userが見つからなかった場合、エラーメッセージを表示する
            else:
                 login_form_out.error.message = "IDまたはパスワードが違います"
                 login_form_out.error.exists = True

    else:
        login_form_in = LoginFormIn()

    # GETリクエストで来た場合はlogin.htmlを返す
    return render(request, "bbs/login.html", {
        "login_form_in": login_form_in,
        "form_out": login_form_out,
    })


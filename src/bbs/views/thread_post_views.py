from django.shortcuts import render, redirect
from django.contrib import messages
from ..models import User
from ..forms_in.thread_post_form_in import thread_post_form_in 


# 共通のログインユーザー取得関数
def _get_login_user(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    return User.objects.filter(user_id=user_id, is_deleted=False).first()


# スレッド新規投稿（入力〜確認画面へ）
def thread_post(request):
    user = _get_login_user(request)
    if not user:
        return redirect("login")

    if request.method == "GET":
        return render(request, "bbs/thread_post.html", {
            "login_user_name": request.session.get("login_user_name"),
        })

    if request.method == "POST":
        # 入力チェックを thread_post_form_in に任せる
        form_in = thread_post_form_in(request.POST)

        if not form_in.is_valid():
            # 重複エラーの場合はメッセージを出して入力画面へ戻す
            if "タイトルが重複しています" in str(form_in.errors.get("title", "")):
                messages.error(request, "タイトルが重複しています")
                return redirect("thread_post")
            # それ以外の空エラーなどはエラーダイアログへ
            return redirect("thread_post_error")

        # チェック済みの綺麗なデータ（cleaned_data）を確認画面へ渡す
        return render(
            request,
            "bbs/dialogs/thread_post_confirm.html",
            form_in.cleaned_data,
        )


# スレッド投稿後の確認とDB登録
def thread_post_confirm(request):
    if request.method != "POST":
        return redirect("thread_post")

    user = _get_login_user(request)
    if not user:
        return redirect("login")

    # 再度フォームで検証（直叩き対策＆二重チェック）
    form_in = thread_post_form_in(request.POST)
    if not form_in.is_valid():
        if "タイトルが重複しています" in str(form_in.errors.get("title", "")):
            messages.error(request, "タイトルが重複しています")
            return redirect("thread_post")
        return redirect("thread_post_error")

    # DB登録
    try:
        form_in.save(user=user)
    except Exception:
        return render(request, "bbs/dialogs/exception.html", status=500)

    return redirect("thread")

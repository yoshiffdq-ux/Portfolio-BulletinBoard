# スレッド新規投稿
from django.shortcuts import render, redirect
from ..models import Thread, Reply, User

# DB登録時、Reply 側の登録失敗時に Thread だけ登録されるのを避けるインポート
from django.db import transaction
from django.contrib import messages

def thread_post(request):
    user_id = request.session.get("user_id")
    user_name = request.session.get("login_user_name")

    # システム側でユーザーの確認
    user = User.objects.filter(
        user_id=user_id,
        is_deleted=False,
    ).first()

    # 仮にログイン状態が確認できなければリダイレクト
    if not user:
        return redirect("login")

    # thread.htmlのスレッド新規投稿ボタン押下時のユーザー情報GET処理
    if request.method == "GET":
        return render(request, "bbs/thread_post.html",{
            "login_user_name" : user_name,
        })

    # スレッド作成後の投稿ボタン押下時のPOST処理
    if request.method == "POST":

        # タイトルの内容を取得して余計な空白を .strip() で除去
        title = (request.POST.get("title") or "").strip()
        body = request.POST.get("body") or ""

        # エラー処理、とりあえず入力が空の時のみの記述
        # 禁止ワードが含まれているかなどの走査は今後考える
        if not title or not body.strip():

            # DLGページにリダイレクト
            return redirect("thread_post_error")
      
        context = {
            "title" : title,
            "body" : body,
        }

        # スレッド投稿確認画面に遷移、context情報を渡して確認画面へ
        return render(
            request, 
            "bbs/dialogs/thread_post_confirm.html", 
            context
        )


# スレッド投稿後の確認とDB登録
def thread_post_confirm(request):

    # POSTリクエスト以外はリダイレクト
    if request.method != "POST":
        return redirect("thread_post")

    # 一応ログイン確認しておく
    user_id = request.session.get("user_id")

    user = User.objects.filter(
        user_id=user_id,
        is_deleted=False
    ).first()

    if not user:
        return redirect("login")

    # thread_post_confirmから渡された値を取得
    # 同じ処理を2回書いているが、外部データをDBに登録する際は毎回確認を行う
    title = (request.POST.get("title") or "").strip()
    body = request.POST.get("body") or ""

    if not title or not body.strip():
        return redirect("thread_post_error")

    # 新しいオブジェクトを生成して入力値をDBに登録

    # 同一タイトルの登録防止
    if Thread.objects.filter(
        title=title,
    ).exists():
        messages.error(request, "タイトルが重複しています")
        return redirect("thread_post")

    # トランザクション処理で例外回避
    try:
        with transaction.atomic():
            # 例外処理用テスト文(exception.htmlへの遷移テストの際にコメントアウト解除してください)
            # raise Exception("Exception test")

            new_thread=Thread.objects.create(
                user=user,
                title=title,
            )

            # Reply の thread は new_thread の FK で参照する
            # スレッド新規投稿のレス番号 number は必ず 1 になる
            Reply.objects.create(
                thread=new_thread,
                user=user,
                number=1,
                body=body,
            )
    except Exception:
        return render(
            request, 
            "bbs/dialogs/exception.html",
            status=500
            )

    # 全ての作業完了後はスレッド一覧画面へ
    return redirect("thread")


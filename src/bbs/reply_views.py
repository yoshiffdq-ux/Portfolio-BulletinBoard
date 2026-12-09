from django.shortcuts import render, redirect
from bbs.models import Reply, Thread, User

# スレッド・レス一覧表示
def reply(request, thread_id):

    # ログインユーザーの確認
    user_id = request.session.get("user_id")

    login_user = User.objects.filter(
        user_id=user_id,
        is_deleted=False,
    ).first()

    # スレッドIDで検索し最初の結果を取得
    # 外部キーに紐づくユーザー情報も併せて取得
    thread = Thread.objects.select_related(
        "user"
    ).filter(
        # テスト: Thread のUUIDベタ打ちで任意のデータ表示(後で消す)
        thread_id="00000002-0000-4000-8000-000000000001"
        # thread_id=thread_id
    ).first()

    # スレッドID（thread）で検索してnumber順にORDER_BY
    replies = Reply.objects.select_related(
        "user"
    ).filter(
        thread=thread
    ).order_by("number")

    # contextに入れてまとめて渡す
    context = {
        "thread" : thread,
        "replies" : replies,
        "login_user" : login_user,
    }

    # 検索結果の返却
    return render(request, "bbs/reply.html", context)

# return render(request, "bbs/thread.html")

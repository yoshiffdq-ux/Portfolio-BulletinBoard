from django.shortcuts import render, redirect
from bbs.models import Reply, Thread, User
from ..forms_out.reply_list_form_out import ReplyListFormOut
from ..beans.thread_bean import ThreadBean
from ..beans.reply_bean import ReplyBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean
from ..beans.user_bean import UserBean

# スレッド・レス一覧表示
def reply(request, thread_id):

    request_thread_id = thread_id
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
        # thread_id="00000002-0000-4000-8000-000000000001"
        thread_id = request_thread_id
    ).first()

    # スレッドID（thread）で検索してnumber順にORDER_BY
    replies = Reply.objects.select_related(
        "user"
    ).filter(
        thread=thread
    ).order_by("number")



    # フォームアウトに埋め込み処理

    form_out = ReplyListFormOut()

    if login_user is not None:
        form_out.session = SessionBean(
            user=UserBean(name=login_user.name),
            exists=True
    )

    if thread is not None:
        form_out.thread = ThreadBean(
            id=thread.thread_id,
            title=thread.title,
            name=thread.user,
            updated_dtm=thread.updated_dtm,
            can_delete=(
                login_user is not None
                and login_user.user_uuid == thread.user_id
            )
        )
        if replies is not None:
            form_out.replies = [
                ReplyBean(
                    id=reply.reply_id,
                    number=reply.number,
                    body=reply.body,
                    name=reply.user.name,
                    can_delete=(
                        login_user is not None
                        and login_user.user_uuid == reply.user_id
                        and reply.number != 1
                    )
                )
                for reply in replies
            ]
        else:
            form_out.error.message = "レス情報を取得できませんでした。"
            form_out.error.exists = True
    else:
        form_out.error.message = "スレッド情報を取得できませんでした。"
        form_out.error.exists = True




    # contextに入れてまとめて渡す
    context = {
        "form_out" : form_out
    }

    # 検索結果の返却
    return render(request, "bbs/reply.html", context)

# return render(request, "bbs/thread.html")

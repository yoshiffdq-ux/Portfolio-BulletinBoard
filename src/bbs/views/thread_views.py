from django.shortcuts import render
from ..models import Thread, User

# DBの特定のカラムを参照するImport
from django.db.models import F

from ..forms_out.thread_list_form_out import ThreadListFormOut
from ..beans.thread_bean import ThreadBean
from ..beans.reply_bean import ReplyBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean
from ..beans.user_bean import UserBean

# スレッド一覧画面
def thread(request):

    # ログインユーザーのセッション情報を取得
    user_id = request.session.get("user_id")
    login_user_name = request.session.get("user_name")

    login_user = User.objects.filter(
        user_id=user_id,
        is_deleted=False,
    ).first()

    # スレッド一覧表示
    # 外部キーに紐づくユーザー情報を select_relatedで併せて取得
    # この場合Userクラスのインポートは不要（Threadが参照しているため）
    threads = Thread.objects.select_related(
        "user"
    # 削除済みユーザーでないこと
    ).filter(
        is_deleted=False

    # created_dtm -> updated_dtm に書き換え
    # updated_dtmを参照し、降順に並び替える、ただしNULLを最後に配置＝Trueとする
    # 仕様上NULLを先頭に持ってくるらしいので、これの処理
    ).order_by(
        F("updated_dtm").desc(nulls_last=True)
    )

    # 埋め込み作業    
    form_out = ThreadListFormOut()

    if login_user is not None:
        form_out.session = SessionBean(
            user=UserBean(name=login_user.name),
            exists=True
        )

    if threads is not None:
        form_out.threads = [
            ThreadBean(
                id=thread.thread_id,
                title=thread.title,
                name=thread.user.name,
                updated_dtm=thread.updated_dtm,
                can_delete=(
                    login_user is not None
                    and login_user.user_uuid == thread.user_id
                )
            )
            for thread in threads
        ]
    else:
        form_out.error.message = "スレッド情報を取得できませんでした。"
        form_out.error.error_flag = True

    # contextに入れてまとめて渡す
    context = {
        "form_out" : form_out
    }

    return render(request, "bbs/thread.html", context)
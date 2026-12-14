from django.shortcuts import render
from ..models import Thread

# DBの特定のカラムを参照するImport
from django.db.models import F

# スレッド一覧画面
def thread(request):

    # ログインユーザーのセッション情報を取得
    user_id = request.session.get("user_id")
    login_user_name = request.session.get("user_name")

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

    # contextにまとめて入れて渡す
    context = {
        "threads" : threads,
        "user_id" : user_id,
        "login_user_name" : login_user_name,
    }

    return render(request, "bbs/thread.html", context)
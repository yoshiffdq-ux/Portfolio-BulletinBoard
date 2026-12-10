from django.shortcuts import render
from ..models import Thread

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

    # DESC created_dtm（降順・新しい順）でソート
    ).order_by(
        "-created_dtm"
    )

    # contextにまとめて入れて渡す
    context = {
        "threads" : threads,
        "user_id" : user_id,
        "login_user_name" : login_user_name,
    }

    return render(request, "bbs/thread.html", context)
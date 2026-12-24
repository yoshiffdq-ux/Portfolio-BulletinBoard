from django.shortcuts import render, redirect
from ..models import Reply, Thread, User
from django.db import transaction
from django.utils import timezone

# レス投稿処理（当該スレッドの内容をthread_idで保持）
def reply_post(request, thread_id):
    if request.method != "POST":
        return redirect("reply", thread_id=thread_id)

    # いつものユーザー認証
    user_name = request.session.get("login_user_name")
    user_id = request.session.get("user_id")

    user = User.objects.filter(
        user_id=user_id,
        is_deleted=False,
    ).first()

    if not user:
        return redirect("login")

    # レス内容の確認（空白のみ処理）
    body = request.POST.get("body") or ""

    if not body.strip():
        return redirect("reply", thread_id=thread_id)

    context = {
        "thread_id" : thread_id,
        "body" : body,
        "login_user_name" : user_name,
    }

    # 確認用DLGにrender
    return render(
        request, 
        "bbs/dialogs/reply_post_confirm.html",
        context,
    )

# レス登録処理
def reply_post_register(request, thread_id):
    if request.method != "POST":
        return redirect("reply", thread_id=thread_id)

    user_id = request.session.get("user_id")
    
    user = User.objects.filter(
        user_id=user_id,
        is_deleted=False,
    ).first()

    if not user:
        return redirect("login")

    # レス入力内容の受け取りと確認
    body = request.POST.get("body") or ""

    if not body.strip():
        return redirect("reply", thread_id=thread_id)

    # レス番号重複回避処理開始
    try:
        with transaction.atomic():
            # 例外テスト
            # raise Exception("例外発生")

            # 対象行ロックしてから処理開始
            thread = Thread.objects.select_for_update().get(
                thread_id=thread_id,
            )

            # 対象スレッドIDの走査
            thread = Thread.objects.filter(
                thread_id=thread_id,
                is_deleted=False,
            ).first()

            if not thread:
                return redirect("thread")

            # ヒットしたスレッドの現在のレス番号を、-number で降順 .first() で最初の値（最大値）として取得
            reply_number = Reply.objects.filter(
                thread=thread,
                is_deleted=False,
            ).order_by("-number").first()

            # レスが存在したら、その最大値 +1 でレス番号を加算していく
            # 新規スレ投稿時のレス番号は絶対に1番目なので、登録時に number=1 処理をしている
            # 故に else: latest_number=1 は不要
            if reply_number:
                latest_number = reply_number.number + 1

            # 一通りの処理が終わったらCreate
            new_reply = Reply.objects.create(
                thread=thread,
                user=user,
                number=latest_number,
                body=body,
                updated_dtm=timezone.now(),
            )

            # 更新日時に現在時刻をセット
            thread.updated_dtm = timezone.now()
            thread.save(update_fields=["updated_dtm"])
        
    except Exception:
        return render(
            request,
            "bbs/dialogs/exception.html",
            status=500
            )

    # ここでRenderするとreply.viewsをスルーしてセッション情報が消えるためRedirect
    return redirect("reply", thread_id=thread_id)
from ..models import Thread, Reply
from django.shortcuts import redirect, get_object_or_404, render
from django.http import HttpResponseBadRequest
from uuid import UUID
from django.db import transaction

# 指定された文字列を返すフレームワーク
from django.contrib import messages

# レス削除（現在の仕様では誰でも消せるので認証過程は割愛）
# と思ったがURLからUUIDを渡さない形、POSTで取得する仕様に変更(今後の仕様変更に備えて)
# スレッドIDとレスIDを引数から削除
def reply_delete(request):

    # POSTリクエストでなければリダイレクト
    if request.method != "POST":
        return redirect("reply", thread_id=thread_id)

    # POSTデータからUUIDを取得(不正な削除処理対策を追記、～32行目)
    thread_id = request.POST.get("thread_id")
    reply_id = request.POST.get("reply_id")

    # UUIDが送信されていない場合
    if not thread_id or not reply_id:
        return HttpResponseBadRequest("削除対象が指定されていません")

    # UUIDの形式として正しいか確認
    try:
        thread_id = UUID(thread_id)
        reply_id = UUID(reply_id)
    except(ValueError, TypeError):
        return HttpResponseBadRequest("不正なIDです。")

    try:
        with transaction.atomic():
            # 例外テスト
            # raise Exception("")

            # 削除連打→404遷移対策
            reply = Reply.objects.filter(
                reply_id=reply_id,
                thread_id=thread_id,
            ).first()

            if reply is not None:

                # 対象スレッドの取得
                # 下記ショートカットで指定された1件を抽出する（今回は親スレと付随するレスID）
                # もしデータが存在しない場合は404エラーを返す
                thread = get_object_or_404(
                    Thread,
                    thread_id=thread_id,
                    is_deleted=False,
                )

                # 対象レスを取得
                reply = get_object_or_404(
                    Reply,
                    reply_id=reply_id,
                    thread=thread,  # 指定されたスレッドに属するレスかどうかも確認
                )

                # スレ主の親レス（number=1）は別処理で削除する
                if reply.number == 1:

                    # エラー時は以下の文言をreply.htmlに渡す
                    messages.error(request, "親レスは削除できません。")
                    return redirect("reply", thread_id=thread_id)

                # レスを物理削除
                reply.delete()

                # 論理削除なら is_deleted = True

            return redirect(
                "reply", 
                thread_id=thread_id
                )

    except Exception:
        return render(
            request, 
            "bbs/dialogs/exception.html",
            status=500
            )
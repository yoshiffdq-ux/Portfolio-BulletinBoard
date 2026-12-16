from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.db import transaction
from ..models import Thread,Reply
from django.contrib import messages
from django.http import HttpResponseBadRequest
from uuid import UUID

# スレッド削除(物理削除)
@require_POST # POSTリクエスト必須デコレーター

def thread_delete(request):

    # POSTデータからUUIDを取得    
    thread_id = request.POST.get("thread_id")

    # UUIDが送信されていない場合
    if not thread_id:
        return HttpResponseBadRequest("削除対象が指定されていません。")

    # UUIDの形式として正しいか検証
    try:
        thread_id = UUID(thread_id)
    except(ValueError, TypeError):
        return HttpResponseBadRequest("不正なIDです。")

    # URLから受け取った thread_id で削除対象のスレッドを1件取得する
    thread = get_object_or_404(
        Thread,
        thread_id=thread_id,
        is_deleted=False,
        )
    
    # スレッドIDの走査
    if not thread_id:
        messages.error(request, "スレッドが存在しません。")
        return redirect("thread")

    # トランザクションを使用してスレッドと関連するレスを削除
    with transaction.atomic():
        # FKに関連するレスを削除
        Reply.objects.filter(
            thread=thread
            ).delete()
        # スレッドを削除
        thread.delete()

    # スレッド一覧画面へ戻る
    return redirect("thread") 

from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Reply


@require_POST
def reply_delete(request):

    # レスIDを取得
    reply_id = request.POST.get("reply_id")

    # 削除対象のレスを取得
    reply = get_object_or_404(Reply, pk=reply_id)

    # スレッドIDを取得
    thread_id = reply.thread_id

    # レス番号が1の場合は削除しない
    if reply.reply_number == 1:
        messages.error(request, "レス番号1は削除できません。")
        return redirect("thread_detail", thread_id=thread_id)

    # レスを削除
    reply.delete()

    # スレッド閲覧画面へ戻る
    return redirect("thread_detail", thread_id=thread_id)
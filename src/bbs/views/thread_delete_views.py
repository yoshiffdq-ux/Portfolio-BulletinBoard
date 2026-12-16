from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.db import transaction
from ..models import Thread,Reply

# スレッド削除(物理削除)
@require_POST
def thread_delete(request,thread_id):

     # URLから受け取った thread_id で削除対象のスレッドを取得する
      thread = get_object_or_404(Thread, pk=thread_id)

    # トランザクションを使用してスレッドと関連するレスを削除
      with transaction.atomic():
        # 関連するレスを削除
        Reply.objects.filter(thread=thread).delete()
        # スレッドを削除
        thread.delete()

     
    # スレッド一覧画面へ戻る
      return redirect("thread") 

   
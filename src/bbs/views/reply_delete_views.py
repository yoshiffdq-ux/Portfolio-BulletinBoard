from django.shortcuts import render
from ..models import Thread, Reply
from django.shortcuts import redirect, get_object_or_404

# 指定された文字列を返すフレームワーク
from django.contrib import messages

# レス削除（現在の仕様では誰でも消せるので認証過程は割愛）
def reply_delete(request, thread_id, reply_id):

    # POSTリクエストでなければリダイレクト
    if request.method != "POST":
        return redirect("reply", thread_id=thread_id)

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
        messages.error = (request, "親レスは削除できません。")
        return redirect("reply", thread_id=thread_id)

    # レスを物理削除
    reply.delete()

    # 論理削除なら is_deleted = True

    # レス一覧に戻る
    return redirect("reply", thread_id=thread_id)
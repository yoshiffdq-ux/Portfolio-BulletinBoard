from django.shortcuts import render


# スレッド削除確認ダイアログ
def thread_delete_confirm(request):
    return render(request, "bbs/thread.html")

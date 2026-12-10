from django.shortcuts import render


# スレッド投稿画面
def thread_post(request):
    return render(request, "bbs/dialogs/thread_post.html")

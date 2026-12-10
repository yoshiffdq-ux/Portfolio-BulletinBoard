from django.shortcuts import render


# レス削除確認
def reply_delete_confirm(request):
    #向き先をあとで変更
    return render(request, "bbs/dialogs/reply_delete_confirm.html")

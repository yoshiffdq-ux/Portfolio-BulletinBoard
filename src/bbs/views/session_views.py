# ナビゲーションバー

from django.shortcuts import render
from django.http import JsonResponse

def get_session(request):
    return JsonResponse({
        "user_id": request.session.get("user_id"),
        "user_name": request.session.get("user_name")
    })

#def get_session(request, id, name):

    # ログインユーザーのセッション情報を取得
    
 #   return JsonResponse({
 #       "user_id": request.session.get("user_id"),
 #       "login_user_name": request.session.get("user_name")
 #   })
       # login_user_name = request.session.get("user_name")
    #)

    # 所得した情報をcontextにまとめて入れて渡す
    # context = {
    #    "user_id" : user_id,
    #    "login_user_name" : login_user_name,
    #}



    # return render(request, "bbs/base.html", context)
from django.urls import path
from django.contrib import admin

from bbs.views import views
from bbs.views import login_views
from bbs.views import logout_views
from bbs.views import thread_views
from bbs.views import thread_post_views
from bbs.views import thread_delete_views
from bbs.views import reply_views
from bbs.views import reply_post_views
from bbs.views import reply_delete_views
from bbs.views import session_views
from bbs.views import index_views
from healthcheck import views as healthcheck_views

urlpatterns = [
    # テスト用遷移ページ
    path("test/", views.test, name="test"),

    # ログアウト処理（実装）
    path("logout/", logout_views.logout, name="logout"),

    # ログイン画面(実装)
    path("admin/", admin.site.urls),
    path("login/", login_views.login, name="login"),

    # ログインエラーダイアログ
    path("login/error/", views.login_error, name="login_error"),

    # ログアウト確認ダイアログ
    path("logout/confirm/", views.logout_confirm, name="logout_confirm"),

    # スレッド閲覧画面(実装)
    path("thread/", thread_views.thread, name="thread"),

    # スレッド投稿画面
    path("thread/post/", thread_post_views.thread_post, name="thread_post"),

    # スレッド投稿確認ダイアログ（入れ子で書く場合は不要なので削除してください。）
    path("thread/post/confirm/", thread_post_views.thread_post_confirm, name="thread_post_confirm"),
    
    # スレッド削除処理(UUID削除)
    path("thread/delete/",
         thread_delete_views.thread_delete,
         name="thread_delete"),

    # スレッド削除確認ダイアログ（表示確認）
    path("thread/delete/confirm/", views.thread_delete_confirm, name="thread_delete_confirm"),

    # スレッド投稿エラーダイアログ
    path("thread/post/error/", views.thread_post_error, name="thread_post_error"),

    # レス一覧画面(スレッドのUUIDを取得)
    path("reply/<uuid:thread_id>/", reply_views.reply, name="reply"),

    # レス削除確認ダイアログ（表示確認）
    path("reply/delete/confirm/", views.reply_delete_confirm, name="reply_delete_confirm"),

    # レス削除処理追加
    path("reply/delete/",
         reply_delete_views.reply_delete,
         name="reply_delete"),

    # レス投稿エラーダイアログ
    path("reply/post/error/", views.reply_post_error, name="reply_post_error"),

    # ↓不要になったら整理する
    
    # レス投稿確認ダイアログ
    path("reply/<uuid:thread_id>/post/confirm",
         reply_post_views.reply_post_register,
         name="reply_post_confirm"),

    # レス登録処理
    path("reply/<uuid:thread_id>/post/",
         reply_post_views.reply_post,
         name="reply_post"),

    # セッション情報取得
    path("session/", session_views.get_session, name="get_session"),

     # index.htmlからTOPページへ移動
     path("index/", index_views.index, name="index"),
     
     # "/"からTOPページへ移動
     path("", index_views.index, name="index"),

     # HTTP500テスト用
     path("test-500/",
          healthcheck_views.test_server_error,
          name="test_server_error"
     ),
]

# HTTP500が返ってきたときに共通例外ハンドラに投げる
handler500 = "bbs.views.views.server_error"

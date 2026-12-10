from django.urls import path
from bbs.views import views
from bbs.views import login_views, logout_views, reply_views, thread_views
from django.contrib import admin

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
    path("thread/post/", views.thread_post, name="thread_post"),

    # スレッド投稿確認ダイアログ★views.pyにメソッド未定義でエラーになるので一時的にコメントアウト）
    # path("thread/post/confirm/", views.thread_post_confirm, name="thread_post_confirm"),

    # スレッド投稿エラーダイアログ
    path("thread/post/error/", views.thread_post_error, name="thread_post_error"),

    # レス一覧画面(スレッドのUUIDを取得)
    path("reply/<uuid:thread_id>/", reply_views.reply, name="reply"),

    # レス投稿確認ダイアログ（post -> delete に修正）
    path("reply/delete/confirm/", views.reply_delete_confirm, name="reply_post_confirm"),

    # レス投稿エラーダイアログ
    path("reply/post/error/", views.reply_post_error, name="reply_post_error"),
]
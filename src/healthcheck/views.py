from django.shortcuts import render
from django.db import connection, DatabaseError


def index(request):
    """開発環境の動作確認画面を表示する。"""

    # PostgreSQL接続確認
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()

        db_status = "正常" if result == (1,) else "異常"

    except DatabaseError:
        db_status = "異常"

    # 表示用CSSクラスの設定
    db_status_class = (
        "status-ok" if db_status == "正常"
        else "status-error"
    )

    # テンプレートへの受け渡し情報
    context = {
        'title': 'Portfolio-BulletinBoard',
        'message': 'HTMLテンプレートの表示に成功しました。',
        'db_status': db_status,
        'db_status_class': db_status_class,
    }

    return render(request, 'healthcheck/index.html', context)

# HTTP500作動確認
def test_server_error(request):
    raise Exception("HTTP500ハンドラテスト")
import uuid

from django.db import models
from django.utils import timezone


# ユーザー
class User(models.Model):
    """ユーザー"""

    # 内部ユーザーID user_uuid UUID PK・NN UUID v4
    user_uuid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, db_comment="内部ユーザーID")
    # ユーザーID user_id VARCHAR(25) NN・UQ なし
    user_id = models.CharField(max_length=25, unique=True, db_comment="ユーザーID")
    # ユーザー名 name VARCHAR(25) NN なし
    name = models.CharField(max_length=25, db_comment="ユーザー名")
    # パスワードハッシュ password_hash VARCHAR(255) NN なし
    password_hash = models.CharField(max_length=255, db_comment="パスワードハッシュ")
    # 登録日時 created_dtm TIMESTAMPTZ NN 現在日時
    created_dtm = models.DateTimeField(default=timezone.now, db_comment="登録日時")
    # 更新日時 updated_dtm TIMESTAMPTZ なし NULL
    updated_dtm = models.DateTimeField(null=True, blank=True, db_comment="更新日時")
    # 削除日時 deleted_dtm TIMESTAMPTZ なし NULL
    deleted_dtm = models.DateTimeField(null=True, blank=True, db_comment="削除日時")
    # 削除済みフラグ is_deleted BOOLEAN NN FALSE
    is_deleted = models.BooleanField(default=False, db_comment="削除済みフラグ")

    class Meta:
        db_table = "m_user"
        db_table_comment = "ユーザー"


# スレッド
class Thread(models.Model):
    """スレッド"""

    # スレッドID thread_id UUID PK・NN UUID v4
    thread_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, db_comment="スレッドID")
    # 内部ユーザーID user_uuid UUID FK・NN なし
    user = models.ForeignKey(User, on_delete=models.RESTRICT, db_column="user_uuid", db_comment="内部ユーザーID")
    # タイトル title VARCHAR(100) NN なし
    title = models.CharField(max_length=100, db_comment="タイトル")
    # 作成日時 created_dtm TIMESTAMPTZ NN 現在日時
    created_dtm = models.DateTimeField(default=timezone.now, db_comment="作成日時")
    # 更新日時 updated_dtm TIMESTAMPTZ なし NULL
    updated_dtm = models.DateTimeField(null=True, blank=True, db_comment="更新日時")
    # 削除日時 deleted_dtm TIMESTAMPTZ なし NULL
    deleted_dtm = models.DateTimeField(null=True, blank=True, db_comment="削除日時")
    # 削除済みフラグ is_deleted BOOLEAN NN FALSE
    is_deleted = models.BooleanField(default=False, db_comment="削除済みフラグ")

    class Meta:
        db_table = "t_thread"
        db_table_comment = "スレッド"


# レス
class Reply(models.Model):
    """レス"""

    # レスID reply_id UUID PK・NN UUID v4
    reply_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, db_comment="レスID")
    # スレッドID thread_id UUID FK・NN なし
    thread = models.ForeignKey(Thread, on_delete=models.RESTRICT, db_column="thread_id", db_comment="スレッドID")
    # 内部ユーザーID user_uuid UUID FK・NN なし
    user = models.ForeignKey(User, on_delete=models.RESTRICT, db_column="user_uuid", db_comment="内部ユーザーID")
    # レス番号 number INTEGER NN・CK なし
    number = models.IntegerField(db_comment="レス番号")
    # 本文 body VARCHAR(2000) NN なし
    body = models.CharField(max_length=2000, db_comment="本文")
    # 投稿日時 posted_dtm TIMESTAMPTZ NN 現在日時
    posted_dtm = models.DateTimeField(default=timezone.now, db_comment="投稿日時")
    # 更新日時 updated_dtm TIMESTAMPTZ なし NULL
    updated_dtm = models.DateTimeField(null=True, blank=True, db_comment="更新日時")
    # 削除日時 deleted_dtm TIMESTAMPTZ なし NULL
    deleted_dtm = models.DateTimeField(null=True, blank=True, db_comment="削除日時")
    # 削除済みフラグ is_deleted BOOLEAN NN FALSE
    is_deleted = models.BooleanField(default=False, db_comment="削除済みフラグ")

    class Meta:
        db_table = "t_reply"
        db_table_comment = "レス"
        constraints = [
            # 複合一意制約 thread_id・number
            models.UniqueConstraint(fields=["thread", "number"], name="uq_t_reply_thread_id_number"),
            # チェック制約 number >= 1
            models.CheckConstraint(condition=models.Q(number__gte=1), name="ck_t_reply_number_positive"),
        ]

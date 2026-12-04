-- 02_create_tables.sql
-- テーブル作成・日本語コメント設定

BEGIN;

-- 日時の管理基準をJSTに統一
SET LOCAL TIME ZONE 'Asia/Tokyo';

-- 1. ユーザー
CREATE TABLE m_user (
    seq_id BIGINT NOT NULL DEFAULT nextval('seq_m_user_seq_id'),
    user_id VARCHAR(25),
    name VARCHAR(25),
    password_hash VARCHAR(255),
    role_id SMALLINT,
    created_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE m_user IS 'ユーザー';
COMMENT ON COLUMN m_user.seq_id IS 'SEQID';
COMMENT ON COLUMN m_user.user_id IS 'ユーザーID';
COMMENT ON COLUMN m_user.name IS 'ユーザー名';
COMMENT ON COLUMN m_user.password_hash IS 'パスワードハッシュ';
COMMENT ON COLUMN m_user.role_id IS '権限ID';
COMMENT ON COLUMN m_user.created_dtm IS '登録日時';
COMMENT ON COLUMN m_user.updated_dtm IS '更新日時';
COMMENT ON COLUMN m_user.deleted_dtm IS '削除日時';
COMMENT ON COLUMN m_user.is_deleted IS '削除済みフラグ';

-- 2. スレッド
CREATE TABLE t_thread (
    thread_id BIGINT NOT NULL DEFAULT nextval('seq_t_thread_thread_id'),
    user_seq_id BIGINT NOT NULL,
    category_id BIGINT,
    title VARCHAR(100),
    created_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE t_thread IS 'スレッド';
COMMENT ON COLUMN t_thread.thread_id IS 'スレッドID';
COMMENT ON COLUMN t_thread.user_seq_id IS 'ユーザーSEQID';
COMMENT ON COLUMN t_thread.category_id IS 'カテゴリID';
COMMENT ON COLUMN t_thread.title IS 'タイトル';
COMMENT ON COLUMN t_thread.created_dtm IS '作成日時';
COMMENT ON COLUMN t_thread.updated_dtm IS '更新日時';
COMMENT ON COLUMN t_thread.deleted_dtm IS '削除日時';
COMMENT ON COLUMN t_thread.is_deleted IS '削除済みフラグ';

-- 3. レス
CREATE TABLE t_reply (
    reply_id BIGINT NOT NULL DEFAULT nextval('seq_t_reply_reply_id'),
    thread_id BIGINT NOT NULL,
    user_seq_id BIGINT NOT NULL,
    number INTEGER,
    body VARCHAR(2000),
    ip_address INET,
    posted_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE t_reply IS 'レス';
COMMENT ON COLUMN t_reply.reply_id IS 'レスID';
COMMENT ON COLUMN t_reply.thread_id IS 'スレッドID';
COMMENT ON COLUMN t_reply.user_seq_id IS 'ユーザーSEQID';
COMMENT ON COLUMN t_reply.number IS 'レス番号';
COMMENT ON COLUMN t_reply.body IS '本文';
COMMENT ON COLUMN t_reply.ip_address IS 'IPアドレス';
COMMENT ON COLUMN t_reply.posted_dtm IS '投稿日時';
COMMENT ON COLUMN t_reply.updated_dtm IS '更新日時';
COMMENT ON COLUMN t_reply.deleted_dtm IS '削除日時';
COMMENT ON COLUMN t_reply.is_deleted IS '削除済みフラグ';

-- 4. カテゴリ
CREATE TABLE m_category (
    category_id BIGINT NOT NULL DEFAULT nextval('seq_m_category_category_id'),
    user_seq_id BIGINT,
    name VARCHAR(25),
    created_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE m_category IS 'カテゴリ';
COMMENT ON COLUMN m_category.category_id IS 'カテゴリID';
COMMENT ON COLUMN m_category.user_seq_id IS 'ユーザーSEQID';
COMMENT ON COLUMN m_category.name IS 'カテゴリ名';
COMMENT ON COLUMN m_category.created_dtm IS '登録日時';
COMMENT ON COLUMN m_category.updated_dtm IS '更新日時';
COMMENT ON COLUMN m_category.deleted_dtm IS '削除日時';
COMMENT ON COLUMN m_category.is_deleted IS '削除済みフラグ';

-- 5. タグ
CREATE TABLE m_tag (
    tag_id BIGINT NOT NULL DEFAULT nextval('seq_m_tag_tag_id'),
    name VARCHAR(9),
    created_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE m_tag IS 'タグ';
COMMENT ON COLUMN m_tag.tag_id IS 'タグID';
COMMENT ON COLUMN m_tag.name IS 'タグ名';
COMMENT ON COLUMN m_tag.created_dtm IS '登録日時';
COMMENT ON COLUMN m_tag.updated_dtm IS '更新日時';
COMMENT ON COLUMN m_tag.deleted_dtm IS '削除日時';
COMMENT ON COLUMN m_tag.is_deleted IS '削除済みフラグ';

-- 6. 通報
CREATE TABLE t_report (
    report_id BIGINT NOT NULL DEFAULT nextval('seq_t_report_report_id'),
    reporter_user_seq_id BIGINT,
    target_user_seq_id BIGINT,
    target_thread_id BIGINT,
    target_reply_id BIGINT,
    reason VARCHAR(1000),
    report_status_id SMALLINT,
    handler_user_seq_id BIGINT,
    handled_dtm TIMESTAMP(0),
    reported_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0)
);

COMMENT ON TABLE t_report IS '通報';
COMMENT ON COLUMN t_report.report_id IS '通報ID';
COMMENT ON COLUMN t_report.reporter_user_seq_id IS '通報者ユーザーSEQID';
COMMENT ON COLUMN t_report.target_user_seq_id IS '対象ユーザーSEQID';
COMMENT ON COLUMN t_report.target_thread_id IS '対象スレッドID';
COMMENT ON COLUMN t_report.target_reply_id IS '対象レスID';
COMMENT ON COLUMN t_report.reason IS '通報理由';
COMMENT ON COLUMN t_report.report_status_id IS '対応状況ID';
COMMENT ON COLUMN t_report.handler_user_seq_id IS '対応者ユーザーSEQID';
COMMENT ON COLUMN t_report.handled_dtm IS '対応日時';
COMMENT ON COLUMN t_report.reported_dtm IS '通報日時';
COMMENT ON COLUMN t_report.updated_dtm IS '更新日時';

-- 7. 禁止ワード
CREATE TABLE m_banned_word (
    banned_word_id BIGINT NOT NULL DEFAULT nextval('seq_m_banned_word_banned_word_id'),
    banned_word VARCHAR(50),
    created_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0),
    updated_dtm TIMESTAMP(0),
    deleted_dtm TIMESTAMP(0),
    is_deleted BOOLEAN DEFAULT FALSE
);

COMMENT ON TABLE m_banned_word IS '禁止ワード';
COMMENT ON COLUMN m_banned_word.banned_word_id IS '禁止ワードID';
COMMENT ON COLUMN m_banned_word.banned_word IS '禁止ワード';
COMMENT ON COLUMN m_banned_word.created_dtm IS '登録日時';
COMMENT ON COLUMN m_banned_word.updated_dtm IS '更新日時';
COMMENT ON COLUMN m_banned_word.deleted_dtm IS '削除日時';
COMMENT ON COLUMN m_banned_word.is_deleted IS '削除済みフラグ';

-- 8. フォロー
CREATE TABLE r_follow (
    follower_user_seq_id BIGINT NOT NULL,
    followee_user_seq_id BIGINT NOT NULL,
    followed_dtm TIMESTAMP(0) DEFAULT LOCALTIMESTAMP(0)
);

COMMENT ON TABLE r_follow IS 'フォロー';
COMMENT ON COLUMN r_follow.follower_user_seq_id IS 'フォロー元ユーザーSEQID';
COMMENT ON COLUMN r_follow.followee_user_seq_id IS 'フォロー先ユーザーSEQID';
COMMENT ON COLUMN r_follow.followed_dtm IS 'フォロー日時';

-- 9. スレッドタグ
CREATE TABLE r_thread_tag (
    thread_id BIGINT NOT NULL,
    tag_id BIGINT NOT NULL
);

COMMENT ON TABLE r_thread_tag IS 'スレッドタグ';
COMMENT ON COLUMN r_thread_tag.thread_id IS 'スレッドID';
COMMENT ON COLUMN r_thread_tag.tag_id IS 'タグID';

-- 10. 権限
CREATE TABLE c_role (
    role_id SMALLINT NOT NULL,
    name VARCHAR(25)
);

COMMENT ON TABLE c_role IS '権限';
COMMENT ON COLUMN c_role.role_id IS '権限ID';
COMMENT ON COLUMN c_role.name IS '権限名';

-- 11. 対応状況
CREATE TABLE c_report_status (
    report_status_id SMALLINT NOT NULL,
    name VARCHAR(25)
);

COMMENT ON TABLE c_report_status IS '対応状況';
COMMENT ON COLUMN c_report_status.report_status_id IS '対応状況ID';
COMMENT ON COLUMN c_report_status.name IS '対応状況名';

COMMIT;

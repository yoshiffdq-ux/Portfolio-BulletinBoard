-- 04_insert_master_data.sql
-- 固定マスタ初期データ登録

BEGIN;

-- 1. 権限マスタ
INSERT INTO c_role (role_id, name)
VALUES
    (1, '一般ユーザー'),
    (2, '管理者');

-- 2. 対応状況マスタ
INSERT INTO c_report_status (report_status_id, name)
VALUES
    (1, '未対応'),
    (2, '対応中'),
    (3, '対応済み');

COMMIT;

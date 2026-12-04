-- 03_add_constraints.sql
-- 制約設定・シーケンス所有関係設定

BEGIN;

-- 1. 主キー制約
ALTER TABLE m_user
    ADD CONSTRAINT pk_m_user PRIMARY KEY (seq_id);

ALTER TABLE t_thread
    ADD CONSTRAINT pk_t_thread PRIMARY KEY (thread_id);

ALTER TABLE t_reply
    ADD CONSTRAINT pk_t_reply PRIMARY KEY (reply_id);

ALTER TABLE m_category
    ADD CONSTRAINT pk_m_category PRIMARY KEY (category_id);

ALTER TABLE m_tag
    ADD CONSTRAINT pk_m_tag PRIMARY KEY (tag_id);

ALTER TABLE t_report
    ADD CONSTRAINT pk_t_report PRIMARY KEY (report_id);

ALTER TABLE m_banned_word
    ADD CONSTRAINT pk_m_banned_word PRIMARY KEY (banned_word_id);

ALTER TABLE r_follow
    ADD CONSTRAINT pk_r_follow PRIMARY KEY (follower_user_seq_id, followee_user_seq_id);

ALTER TABLE r_thread_tag
    ADD CONSTRAINT pk_r_thread_tag PRIMARY KEY (thread_id, tag_id);

ALTER TABLE c_role
    ADD CONSTRAINT pk_c_role PRIMARY KEY (role_id);

ALTER TABLE c_report_status
    ADD CONSTRAINT pk_c_report_status PRIMARY KEY (report_status_id);

-- 2. 外部キー制約
ALTER TABLE m_user
    ADD CONSTRAINT fk_m_user_role_id
    FOREIGN KEY (role_id) REFERENCES c_role (role_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_thread
    ADD CONSTRAINT fk_t_thread_user_seq_id
    FOREIGN KEY (user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_thread
    ADD CONSTRAINT fk_t_thread_category_id
    FOREIGN KEY (category_id) REFERENCES m_category (category_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_reply
    ADD CONSTRAINT fk_t_reply_user_seq_id
    FOREIGN KEY (user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_reply
    ADD CONSTRAINT fk_t_reply_thread_id
    FOREIGN KEY (thread_id) REFERENCES t_thread (thread_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE m_category
    ADD CONSTRAINT fk_m_category_user_seq_id
    FOREIGN KEY (user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_reporter_user_seq_id
    FOREIGN KEY (reporter_user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_handler_user_seq_id
    FOREIGN KEY (handler_user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_target_user_seq_id
    FOREIGN KEY (target_user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_target_thread_id
    FOREIGN KEY (target_thread_id) REFERENCES t_thread (thread_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_target_reply_id
    FOREIGN KEY (target_reply_id) REFERENCES t_reply (reply_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE t_report
    ADD CONSTRAINT fk_t_report_report_status_id
    FOREIGN KEY (report_status_id) REFERENCES c_report_status (report_status_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE r_follow
    ADD CONSTRAINT fk_r_follow_follower_user_seq_id
    FOREIGN KEY (follower_user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE r_follow
    ADD CONSTRAINT fk_r_follow_followee_user_seq_id
    FOREIGN KEY (followee_user_seq_id) REFERENCES m_user (seq_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE r_thread_tag
    ADD CONSTRAINT fk_r_thread_tag_thread_id
    FOREIGN KEY (thread_id) REFERENCES t_thread (thread_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

ALTER TABLE r_thread_tag
    ADD CONSTRAINT fk_r_thread_tag_tag_id
    FOREIGN KEY (tag_id) REFERENCES m_tag (tag_id)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT
    NOT DEFERRABLE;

-- 3. 一意制約
ALTER TABLE m_user
    ADD CONSTRAINT uq_m_user_user_id UNIQUE (user_id);

ALTER TABLE t_reply
    ADD CONSTRAINT uq_t_reply_thread_id_number UNIQUE (thread_id, number);

-- 4. チェック制約
ALTER TABLE t_reply
    ADD CONSTRAINT ck_t_reply_number_positive CHECK (number >= 1);

-- 5. シーケンス所有関係
ALTER SEQUENCE seq_m_user_seq_id
    OWNED BY m_user.seq_id;

ALTER SEQUENCE seq_t_thread_thread_id
    OWNED BY t_thread.thread_id;

ALTER SEQUENCE seq_t_reply_reply_id
    OWNED BY t_reply.reply_id;

ALTER SEQUENCE seq_m_category_category_id
    OWNED BY m_category.category_id;

ALTER SEQUENCE seq_m_tag_tag_id
    OWNED BY m_tag.tag_id;

ALTER SEQUENCE seq_t_report_report_id
    OWNED BY t_report.report_id;

ALTER SEQUENCE seq_m_banned_word_banned_word_id
    OWNED BY m_banned_word.banned_word_id;

COMMIT;

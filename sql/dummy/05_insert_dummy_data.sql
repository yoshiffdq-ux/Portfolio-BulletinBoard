-- 05_insert_dummy_data.sql
-- ユーザーダミーデータ登録

BEGIN;

INSERT INTO m_user (
    user_id,
    name,
    password_hash,
    role_id
)
VALUES
    ('yanineko',   'ヤニねこ', '1234', 1),
    ('sakeneko',   '酒ねこ',   '1234', 1),
    ('kusoneko',   'クソねこ', '1234', 1),
    ('admin',      '管理人',   '1234', 2),
    ('imoutoneko', '妹ねこ',   '1234', 1);


-- 06_insert_dummy_threads.sql
-- スレッドダミーデータ登録


INSERT INTO t_thread (
    user_seq_id,
    title
)
VALUES
    ((SELECT seq_id FROM m_user WHERE user_id = 'yanineko'),
     'タバコが値上がりしてつらい'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'yanineko'),
     '今日も仕事に行きたくない'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'sakeneko'),
     'おすすめのおつまみ教えて'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'sakeneko'),
     '昼から飲む酒はうまい'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'kusoneko'),
     '暇だから雑談しようぜ'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'kusoneko'),
     '最近面白かった漫画を教えて'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'imoutoneko'),
     '姉の生活習慣について相談'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'imoutoneko'),
     'おすすめの節約方法'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'admin'),
     '掲示板の利用ルールについて'),

    ((SELECT seq_id FROM m_user WHERE user_id = 'admin'),
     'アパートの住民へのお知らせ');



-- 07_insert_dummy_replies.sql
-- レスダミーデータ登録


INSERT INTO t_reply (
    thread_id,
    user_seq_id,
    number,
    body,
    ip_address
)
SELECT
    (SELECT thread_id
     FROM t_thread
     WHERE title = d.thread_title),
    (SELECT seq_id
     FROM m_user
     WHERE user_id = d.user_id),
    d.number,
    d.body,
    '127.0.0.1'::INET
FROM (
    VALUES

    -- 1. タバコが値上がりしてつらい
    ('タバコが値上がりしてつらい',
     'yanineko', 1, 'また値上がりした。生活が苦しい。'),
    ('タバコが値上がりしてつらい',
     'sakeneko', 2, '酒も値上がりしてるぞ。'),
    ('タバコが値上がりしてつらい',
     'kusoneko', 3, '働けばいいのでは？'),
    ('タバコが値上がりしてつらい',
     'imoutoneko', 4, 'これを機に禁煙したら？'),
    ('タバコが値上がりしてつらい',
     'admin', 5, 'まずは家賃を払ってください。'),

    -- 2. 今日も仕事に行きたくない
    ('今日も仕事に行きたくない',
     'yanineko', 1, '布団から出たくない。'),
    ('今日も仕事に行きたくない',
     'sakeneko', 2, '仕事終わりの一杯を楽しみにしよう。'),
    ('今日も仕事に行きたくない',
     'kusoneko', 3, '毎日言ってないか？'),
    ('今日も仕事に行きたくない',
     'imoutoneko', 4, '遅刻するよ。'),
    ('今日も仕事に行きたくない',
     'admin', 5, '無理せず頑張ってください。'),

    -- 3. おすすめのおつまみ教えて
    ('おすすめのおつまみ教えて',
     'sakeneko', 1, '安くてうまいおつまみを探してる。'),
    ('おすすめのおつまみ教えて',
     'yanineko', 2, '枝豆でいいんじゃない？'),
    ('おすすめのおつまみ教えて',
     'kusoneko', 3, 'ポテトチップス一択。'),
    ('おすすめのおつまみ教えて',
     'imoutoneko', 4, '冷ややっこがおすすめ。'),
    ('おすすめのおつまみ教えて',
     'admin', 5, '焼き鳥はいかがでしょうか。'),

    -- 4. 昼から飲む酒はうまい
    ('昼から飲む酒はうまい',
     'sakeneko', 1, '休日の昼飲みは最高だ。'),
    ('昼から飲む酒はうまい',
     'yanineko', 2, '休日じゃなくても飲んでない？'),
    ('昼から飲む酒はうまい',
     'kusoneko', 3, '今日は何を飲んでるんだ？'),
    ('昼から飲む酒はうまい',
     'imoutoneko', 4, '飲みすぎには気をつけて。'),
    ('昼から飲む酒はうまい',
     'admin', 5, '近隣への騒音にはご注意ください。'),

    -- 5. 暇だから雑談しようぜ
    ('暇だから雑談しようぜ',
     'kusoneko', 1, '誰か暇なやついない？'),
    ('暇だから雑談しようぜ',
     'yanineko', 2, '暇だけど金がない。'),
    ('暇だから雑談しようぜ',
     'sakeneko', 3, '今から買い物に行くところ。'),
    ('暇だから雑談しようぜ',
     'imoutoneko', 4, '今日は部屋の掃除をしてる。'),
    ('暇だから雑談しようぜ',
     'admin', 5, '共用部分の掃除もお願いします。'),

    -- 6. 最近面白かった漫画を教えて
    ('最近面白かった漫画を教えて',
     'kusoneko', 1, '何か面白い漫画ない？'),
    ('最近面白かった漫画を教えて',
     'yanineko', 2, '無料で読める漫画がいい。'),
    ('最近面白かった漫画を教えて',
     'sakeneko', 3, 'グルメ漫画をよく読んでる。'),
    ('最近面白かった漫画を教えて',
     'imoutoneko', 4, '日常系の漫画がおすすめ。'),
    ('最近面白かった漫画を教えて',
     'admin', 5, '昔の漫画を読み返すのもいいですよ。'),

    -- 7. 姉の生活習慣について相談
    ('姉の生活習慣について相談',
     'imoutoneko', 1, '姉の生活習慣を改善したい。'),
    ('姉の生活習慣について相談',
     'yanineko', 2, '余計なお世話だ。'),
    ('姉の生活習慣について相談',
     'sakeneko', 3, 'まずは早寝早起きかな。'),
    ('姉の生活習慣について相談',
     'kusoneko', 4, '本人にやる気がないと無理だろ。'),
    ('姉の生活習慣について相談',
     'admin', 5, '定期的な部屋の掃除をお願いします。'),

    -- 8. おすすめの節約方法
    ('おすすめの節約方法',
     'imoutoneko', 1, '食費を節約する方法を教えて。'),
    ('おすすめの節約方法',
     'yanineko', 2, 'もやしは安くて助かる。'),
    ('おすすめの節約方法',
     'sakeneko', 3, '自炊すると結構節約できるぞ。'),
    ('おすすめの節約方法',
     'kusoneko', 4, '無駄な買い物を減らそう。'),
    ('おすすめの節約方法',
     'admin', 5, '毎月の支出を記録するといいですよ。'),

    -- 9. 掲示板の利用ルールについて
    ('掲示板の利用ルールについて',
     'admin', 1, '他の利用者に配慮して投稿してください。'),
    ('掲示板の利用ルールについて',
     'yanineko', 2, '了解しました。'),
    ('掲示板の利用ルールについて',
     'sakeneko', 3, 'ルールを守って利用します。'),
    ('掲示板の利用ルールについて',
     'kusoneko', 4, '禁止事項はどこで確認できる？'),
    ('掲示板の利用ルールについて',
     'imoutoneko', 5, '利用ルールの周知ありがとうございます。'),

    -- 10. アパートの住民へのお知らせ
    ('アパートの住民へのお知らせ',
     'admin', 1, '今週末に共用部分の清掃を行います。'),
    ('アパートの住民へのお知らせ',
     'yanineko', 2, '何時からですか？'),
    ('アパートの住民へのお知らせ',
     'sakeneko', 3, '参加できると思います。'),
    ('アパートの住民へのお知らせ',
     'kusoneko', 4, '掃除道具は必要ですか？'),
    ('アパートの住民へのお知らせ',
     'imoutoneko', 5, '姉と一緒に参加します。')

) AS d (
    thread_title,
    user_id,
    number,
    body
);

COMMIT;
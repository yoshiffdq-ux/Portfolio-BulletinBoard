# 物理DM図 ver99
## 1. 設計方針
PostgreSQLを対象とし、論理DM ver99とDB命名辞書に準拠する。全11テーブルを定義し、ver1ではユーザー・スレッド・レスの3テーブルを使用する。物理DMのver1は別途作成しない。未実装機能の制約は段階的に追加する。日時はTIMESTAMP(0)、JST（接続セッションのタイムゾーンをAsia/Tokyoに統一）とする。
## 2. 物理DM図
![物理DM図ver99](./image/物理DM図ver99.svg)
IE記法の多重度は現時点のDB制約を表す。親側はFKのNULL許容に従い、子側はすべて0..N。スレッドに初回レスが必須という業務ルールはアプリケーションで保証する。破線⑪〜⑬は通報対象のXOR候補（DB制約は保留）を示す。
## 3. テーブル一覧
| 物理名 | 論理名 | カラム数 | 使用範囲 |
|---|---|---:|---|
| `m_user` | ユーザー | 9 | ver1 |
| `t_thread` | スレッド | 8 | ver1 |
| `t_reply` | レス | 10 | ver1 |
| `m_category` | カテゴリ | 7 | 追加機能 |
| `m_tag` | タグ | 6 | 追加機能 |
| `t_report` | 通報 | 11 | 追加機能 |
| `m_banned_word` | 禁止ワード | 6 | 追加機能 |
| `r_follow` | フォロー | 3 | 追加機能 |
| `r_thread_tag` | スレッドタグ | 2 | 追加機能 |
| `c_role` | 権限 | 2 | 追加機能 |
| `c_report_status` | 対応状況 | 2 | 追加機能 |

## 4. テーブル定義
PK：主キー、FK：外部キー、UQ：一意制約、CK：チェック制約。UQ※は複合一意制約。—は設定なし。各テーブルをクリックして展開する。

<details>
<summary>1. m_user（ユーザー） — 9カラム / ver1</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| SEQID | `seq_id` | `BIGINT` | PK | 不可 | `nextval('seq_m_user_seq_id')` |
| ユーザーID | `user_id` | `VARCHAR(25)` | UQ | 可 | — |
| ユーザー名 | `name` | `VARCHAR(25)` | — | 可 | — |
| パスワードハッシュ | `password_hash` | `VARCHAR(255)` | — | 可 | — |
| 権限ID | `role_id` | `SMALLINT` | FK | 可 | — |
| 登録日時 | `created_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_m_user`（`seq_id`）

- 外部キー `fk_m_user_role_id`：`role_id` → `c_role.role_id`
- 一意制約 `uq_m_user_user_id`：`user_id`
- シーケンス：`seq_m_user_seq_id`（OWNED BY `m_user.seq_id`）

</details>


<details>
<summary>2. t_thread（スレッド） — 8カラム / ver1</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| スレッドID | `thread_id` | `BIGINT` | PK | 不可 | `nextval('seq_t_thread_thread_id')` |
| ユーザーSEQID | `user_seq_id` | `BIGINT` | FK | 不可 | — |
| カテゴリID | `category_id` | `BIGINT` | FK | 可 | — |
| タイトル | `title` | `VARCHAR(100)` | — | 可 | — |
| 作成日時 | `created_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_t_thread`（`thread_id`）

- 外部キー `fk_t_thread_user_seq_id`：`user_seq_id` → `m_user.seq_id`
- 外部キー `fk_t_thread_category_id`：`category_id` → `m_category.category_id`
- シーケンス：`seq_t_thread_thread_id`（OWNED BY `t_thread.thread_id`）

</details>


<details>
<summary>3. t_reply（レス） — 10カラム / ver1</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| レスID | `reply_id` | `BIGINT` | PK | 不可 | `nextval('seq_t_reply_reply_id')` |
| スレッドID | `thread_id` | `BIGINT` | FK・UQ※ | 不可 | — |
| ユーザーSEQID | `user_seq_id` | `BIGINT` | FK | 不可 | — |
| レス番号 | `number` | `INTEGER` | UQ※・CK | 可 | — |
| 本文 | `body` | `VARCHAR(2000)` | — | 可 | — |
| IPアドレス | `ip_address` | `INET` | — | 可 | — |
| 投稿日時 | `posted_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_t_reply`（`reply_id`）

- 外部キー `fk_t_reply_user_seq_id`：`user_seq_id` → `m_user.seq_id`
- 外部キー `fk_t_reply_thread_id`：`thread_id` → `t_thread.thread_id`
- 一意制約 `uq_t_reply_thread_id_number`：`(thread_id, number)`
- チェック制約 `ck_t_reply_number_positive`：`CHECK (number >= 1)`
- シーケンス：`seq_t_reply_reply_id`（OWNED BY `t_reply.reply_id`）

</details>


<details>
<summary>4. m_category（カテゴリ） — 7カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| カテゴリID | `category_id` | `BIGINT` | PK | 不可 | `nextval('seq_m_category_category_id')` |
| ユーザーSEQID | `user_seq_id` | `BIGINT` | FK | 可 | — |
| カテゴリ名 | `name` | `VARCHAR(25)` | — | 可 | — |
| 登録日時 | `created_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_m_category`（`category_id`）

- 外部キー `fk_m_category_user_seq_id`：`user_seq_id` → `m_user.seq_id`
- シーケンス：`seq_m_category_category_id`（OWNED BY `m_category.category_id`）

</details>


<details>
<summary>5. m_tag（タグ） — 6カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| タグID | `tag_id` | `BIGINT` | PK | 不可 | `nextval('seq_m_tag_tag_id')` |
| タグ名 | `name` | `VARCHAR(9)` | — | 可 | — |
| 登録日時 | `created_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_m_tag`（`tag_id`）

- シーケンス：`seq_m_tag_tag_id`（OWNED BY `m_tag.tag_id`）

</details>


<details>
<summary>6. t_report（通報） — 11カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| 通報ID | `report_id` | `BIGINT` | PK | 不可 | `nextval('seq_t_report_report_id')` |
| 通報者ユーザーSEQID | `reporter_user_seq_id` | `BIGINT` | FK | 可 | — |
| 対象ユーザーSEQID | `target_user_seq_id` | `BIGINT` | FK | 可 | — |
| 対象スレッドID | `target_thread_id` | `BIGINT` | FK | 可 | — |
| 対象レスID | `target_reply_id` | `BIGINT` | FK | 可 | — |
| 通報理由 | `reason` | `VARCHAR(1000)` | — | 可 | — |
| 対応状況ID | `report_status_id` | `SMALLINT` | FK | 可 | — |
| 対応者ユーザーSEQID | `handler_user_seq_id` | `BIGINT` | FK | 可 | — |
| 対応日時 | `handled_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 通報日時 | `reported_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |

主キー：`pk_t_report`（`report_id`）

- 外部キー `fk_t_report_reporter_user_seq_id`：`reporter_user_seq_id` → `m_user.seq_id`
- 外部キー `fk_t_report_handler_user_seq_id`：`handler_user_seq_id` → `m_user.seq_id`
- 外部キー `fk_t_report_target_user_seq_id`：`target_user_seq_id` → `m_user.seq_id`
- 外部キー `fk_t_report_target_thread_id`：`target_thread_id` → `t_thread.thread_id`
- 外部キー `fk_t_report_target_reply_id`：`target_reply_id` → `t_reply.reply_id`
- 外部キー `fk_t_report_report_status_id`：`report_status_id` → `c_report_status.report_status_id`
- シーケンス：`seq_t_report_report_id`（OWNED BY `t_report.report_id`）

</details>


<details>
<summary>7. m_banned_word（禁止ワード） — 6カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| 禁止ワードID | `banned_word_id` | `BIGINT` | PK | 不可 | `nextval('seq_m_banned_word_banned_word_id')` |
| 禁止ワード | `banned_word` | `VARCHAR(50)` | — | 可 | — |
| 登録日時 | `created_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |
| 更新日時 | `updated_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除日時 | `deleted_dtm` | `TIMESTAMP(0)` | — | 可 | — |
| 削除済みフラグ | `is_deleted` | `BOOLEAN` | — | 可 | `FALSE` |

主キー：`pk_m_banned_word`（`banned_word_id`）

- シーケンス：`seq_m_banned_word_banned_word_id`（OWNED BY `m_banned_word.banned_word_id`）

</details>


<details>
<summary>8. r_follow（フォロー） — 3カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| フォロー元ユーザーSEQID | `follower_user_seq_id` | `BIGINT` | PK・FK | 不可 | — |
| フォロー先ユーザーSEQID | `followee_user_seq_id` | `BIGINT` | PK・FK | 不可 | — |
| フォロー日時 | `followed_dtm` | `TIMESTAMP(0)` | — | 可 | `LOCALTIMESTAMP(0)` |

主キー：`pk_r_follow`（`follower_user_seq_id`、`followee_user_seq_id`）

- 外部キー `fk_r_follow_follower_user_seq_id`：`follower_user_seq_id` → `m_user.seq_id`
- 外部キー `fk_r_follow_followee_user_seq_id`：`followee_user_seq_id` → `m_user.seq_id`

</details>


<details>
<summary>9. r_thread_tag（スレッドタグ） — 2カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| スレッドID | `thread_id` | `BIGINT` | PK・FK | 不可 | — |
| タグID | `tag_id` | `BIGINT` | PK・FK | 不可 | — |

主キー：`pk_r_thread_tag`（`thread_id`、`tag_id`）

- 外部キー `fk_r_thread_tag_thread_id`：`thread_id` → `t_thread.thread_id`
- 外部キー `fk_r_thread_tag_tag_id`：`tag_id` → `m_tag.tag_id`

</details>


<details>
<summary>10. c_role（権限） — 2カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| 権限ID | `role_id` | `SMALLINT` | PK | 不可 | — |
| 権限名 | `name` | `VARCHAR(25)` | — | 可 | — |

主キー：`pk_c_role`（`role_id`）

- 固定値を使用する。具体的な初期データは未確定。

</details>


<details>
<summary>11. c_report_status（対応状況） — 2カラム</summary>

| 論理名 | カラム名 | データ型 | キー・制約 | NULL許容 | デフォルト値 |
|---|---|---|---|---|---|
| 対応状況ID | `report_status_id` | `SMALLINT` | PK | 不可 | — |
| 対応状況名 | `name` | `VARCHAR(25)` | — | 可 | — |

主キー：`pk_c_report_status`（`report_status_id`）

- 固定値を使用する。具体的な初期データは未確定。

</details>

## 5. リレーションシップ
| No. | 参照先 | 参照元 | 関係 | 親側多重度 | 子側多重度 |
|---:|---|---|---|---|---|
| 1 | `m_user.seq_id` | `t_thread.user_seq_id` | 作成する | 1 | 0..N |
| 2 | `m_user.seq_id` | `t_reply.user_seq_id` | 投稿する | 1 | 0..N |
| 3 | `t_thread.thread_id` | `t_reply.thread_id` | 包含する | 1 | 0..N |
| 4 | `m_category.category_id` | `t_thread.category_id` | 分類する | 0..1 | 0..N |
| 5 | `t_thread.thread_id` | `r_thread_tag.thread_id` | タグ付けする | 1 | 0..N |
| 6 | `m_tag.tag_id` | `r_thread_tag.tag_id` | 使用される | 1 | 0..N |
| 7 | `m_user.seq_id` | `r_follow.follower_user_seq_id` | フォロー元となる | 1 | 0..N |
| 8 | `m_user.seq_id` | `r_follow.followee_user_seq_id` | フォロー先となる | 1 | 0..N |
| 9 | `m_user.seq_id` | `t_report.reporter_user_seq_id` | 通報する | 0..1 | 0..N |
| 10 | `m_user.seq_id` | `t_report.handler_user_seq_id` | 対応する | 0..1 | 0..N |
| 11 | `m_user.seq_id` | `t_report.target_user_seq_id` | 通報対象 | 0..1 | 0..N |
| 12 | `t_thread.thread_id` | `t_report.target_thread_id` | 通報対象 | 0..1 | 0..N |
| 13 | `t_reply.reply_id` | `t_report.target_reply_id` | 通報対象 | 0..1 | 0..N |
| 14 | `m_user.seq_id` | `m_category.user_seq_id` | 登録する | 0..1 | 0..N |
| 15 | `c_role.role_id` | `m_user.role_id` | 付与する | 0..1 | 0..N |
| 16 | `c_report_status.report_status_id` | `t_report.report_status_id` | 状態を示す | 0..1 | 0..N |

全16外部キーは `ON DELETE RESTRICT ON UPDATE RESTRICT NOT DEFERRABLE` とする。主キー変更は原則禁止。
## 6. 制約・デフォルト値
- NOT NULL：全主キー構成13カラムとver1の外部キー3カラムのみ。残り50カラムはNULL許容。
- UNIQUE：ユーザーID、スレッドID＋レス番号の2件。通常のUNIQUEはNULLの重複を許容する。
- CHECK：レス番号1以上の1件。NULLは通過する。
- 保留するUNIQUE：カテゴリ名、タグ名、禁止ワード、権限名、対応状況名。
- 保留するCHECK：通報対象XOR、論理削除整合性、通報対応整合性、空文字防止、日時前後関係、自己通報禁止。
- 登録・作成・投稿・通報・フォロー日時はLOCALTIMESTAMP(0)、削除済みフラグはFALSE。更新・削除・対応日時などは設定なし。明示的なNULLにはデフォルトは適用されない。
- 自動採番7カラムにはnextvalを設定する。
## 7. 採番方式
全7シーケンス：AS BIGINT、START WITH 1、INCREMENT BY 1、MINVALUE 1、MAXVALUE 9223372036854775807、NO CYCLE、CACHE 1。対象カラムにnextvalのデフォルトとOWNED BYを設定する。ロールバック等による欠番を許容する。固定マスタは固定値、中間テーブルは採番なし。
レス番号はスレッドごとに1から開始し、削除済みを含む `COALESCE(MAX(number), 0) + 1` で採番する。削除番号は再利用しない。対象スレッドの行ロック、採番、登録を同一トランザクションで実行し、全投稿経路で同じロック手順を使用する。
## 8. 削除方式
| テーブル | 削除方式・関連処理 |
|---|---|
| `m_user` | 論理削除。投稿・フォロー保持 |
| `t_thread` | 論理削除。全レスも論理削除 |
| `t_reply` | 論理削除。初回レス単独削除禁止 |
| `m_category` | 論理削除。所属スレッド・レスも論理削除 |
| `m_tag` | 論理削除。関連スレッドタグを物理削除 |
| `t_report` | 削除機能なし |
| `m_banned_word` | 論理削除。既存投稿に影響なし |
| `r_follow` | 物理削除 |
| `r_thread_tag` | 物理削除 |
| `c_role` | 削除機能なし |
| `c_report_status` | 削除機能なし |

論理削除の連鎖はアプリケーション側で同一トランザクション内に実行する。論理削除済み参照先の有効性はアプリケーションで確認する。
## 9. インデックス
独自インデックスは設定しない。PK11件・UQ2件による自動生成13件のみ。検索性能に応じて追加を検討する。
## 10. 実装上の注意・保留事項
- ver1で使用する3テーブル以外もFKの参照先として必要なテーブルは作成する。権限・カテゴリの利用は段階的に開始する。
- NULL許容の必須入力（ログインID、パスワード、タイトル、本文、レス番号等）はアプリケーションで検証する。削除フラグのNULLも考慮する。
- スレッドと初回レスは同一トランザクションで登録する。
- 通報対象XOR等の保留制約は業務ルールの廃止を意味しない。
- 固定マスタ初期値、名称再利用の可否、保留制約の追加時期は未確定。
- ver1の削除権限は誰でも削除可能とし、最終機能では作成者または管理者とする。
## 11. 集計
| 項目 | 件数 |
|---|---:|
| テーブル | 11 |
| カラム | 66 |
| PK | 11 |
| FK | 16 |
| NOT NULL対象 | 16 |
| NULL許容 | 50 |
| UQ | 2 |
| CHECK | 1 |
| シーケンス | 7 |
| 自動生成インデックス | 13 |
| 独自インデックス | 0 |

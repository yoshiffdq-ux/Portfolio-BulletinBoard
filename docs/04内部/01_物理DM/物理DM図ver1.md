# 物理DM図 Ver.1

## 1. 設計対象テーブル

| テーブル名 | 論理名 |
| --- | --- |
| m_user | ユーザー |
| t_thread | スレッド |
| t_reply | レス |

## 2. カラム定義

### 2.1 m_user（ユーザー）

| 論理名 | カラム名 | データ型 | キー・制約 | 初期値 |
| --- | --- | --- | --- | --- |
| 内部ユーザーID | user_uuid | UUID | PK, NN | UUID v4 |
| ユーザーID | user_id | VARCHAR(25) | NN, UQ | — |
| ユーザー名 | name | VARCHAR(25) | NN | — |
| パスワードハッシュ | password_hash | VARCHAR(255) | NN | — |
| 登録日時 | created_dtm | TIMESTAMPTZ | NN | 現在日時 |
| 更新日時 | updated_dtm | TIMESTAMPTZ | — | NULL |
| 削除日時 | deleted_dtm | TIMESTAMPTZ | — | NULL |
| 削除済みフラグ | is_deleted | BOOLEAN | NN | FALSE |

### 2.2 t_thread（スレッド）

| 論理名 | カラム名 | データ型 | キー・制約 | 初期値 |
| --- | --- | --- | --- | --- |
| スレッドID | thread_id | UUID | PK, NN | UUID v4 |
| 内部ユーザーID | user_uuid | UUID | FK, NN | — |
| タイトル | title | VARCHAR(100) | NN | — |
| 作成日時 | created_dtm | TIMESTAMPTZ | NN | 現在日時 |
| 更新日時 | updated_dtm | TIMESTAMPTZ | — | NULL |
| 削除日時 | deleted_dtm | TIMESTAMPTZ | — | NULL |
| 削除済みフラグ | is_deleted | BOOLEAN | NN | FALSE |

### 2.3 t_reply（レス）

| 論理名 | カラム名 | データ型 | キー・制約 | 初期値 |
| --- | --- | --- | --- | --- |
| レスID | reply_id | UUID | PK, NN | UUID v4 |
| スレッドID | thread_id | UUID | FK, NN | — |
| 内部ユーザーID | user_uuid | UUID | FK, NN | — |
| レス番号 | number | INTEGER | NN, CK | — |
| 本文 | body | VARCHAR(2000) | NN | — |
| 投稿日時 | posted_dtm | TIMESTAMPTZ | NN | 現在日時 |
| 更新日時 | updated_dtm | TIMESTAMPTZ | — | NULL |
| 削除日時 | deleted_dtm | TIMESTAMPTZ | — | NULL |
| 削除済みフラグ | is_deleted | BOOLEAN | NN | FALSE |

## 3. リレーションシップ定義

| テーブルA | 関連名 | テーブルB | A側 | B側 |
| --- | --- | --- | --- | --- |
| m_user | 作成する | t_thread | 1 | 0..N |
| m_user | 投稿する | t_reply | 1 | 0..N |
| t_thread | 含む | t_reply | 1 | 1..N |

多重度は論理DM図に準拠する。1..Nの最小件数は別途アプリケーション側で管理する。

## 4. 外部キー・追加制約

### 4.1 外部キー

| 参照元 | 外部キー | 参照先 | 参照先カラム |
| --- | --- | --- | --- |
| t_thread | user_uuid | m_user | user_uuid |
| t_reply | user_uuid | m_user | user_uuid |
| t_reply | thread_id | t_thread | thread_id |

### 4.2 追加制約

| 対象テーブル | 制約 | 対象・条件 |
| --- | --- | --- |
| t_reply | 複合UQ | (thread_id, number) |
| t_reply | CK | `number >= 1` |

## 5. 初期値の管理

UUID v4・現在日時・FALSEはDjango側で設定する想定とし、DBのDEFAULTとは区別する。NULLは値なしを表す。

## 6. インデックス設計

主キー・一意制約・外部キーに対する標準のインデックスを利用する。追加設計は行わない。

## 7. 物理DM図

![物理DM図Ver.1](./image/物理DM図ver1.svg)

表記方法については[README](./README.md)を参照する。

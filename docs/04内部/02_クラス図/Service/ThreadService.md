# ThreadService クラス設計書

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| 対象バージョン | Ver.2 |
| クラス名 | ThreadService |
| ファイル | `src/bbs/services/thread_service.py` |
| 責務 | スレッドに関するデータ操作 |

スレッドの取得・登録・更新・論理削除・物理削除を担当する。

共通設計方針は [README.md](./README.md) を参照する。

## 2. クラス図

```mermaid
classDiagram
    class ThreadService {
        <<Service>>
        +get_all(order_by) list~Thread~$
        +get_many(order_by, **conditions) list~Thread~$
        +get_one(**conditions) Thread$
        +create(user_id, title) Thread$
        +update(thread_id, **fields) None$
        +logical_delete_one(thread_id) None$
        +physical_delete_one(thread_id) None$
    }
    class Thread {
        <<Model>>
    }
    ThreadService ..> Thread : CRUD
```

`$` はstaticメソッドを表す。クラス図では引数名を示し、型・既定値はメソッド一覧に記載する。

## 3. メソッド一覧

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| get_all | `*, order_by: tuple[str, ...] = ()` | `list[Thread]` |
| get_many | `*, order_by: tuple[str, ...] = (), **conditions` | `list[Thread]` |
| get_one | `**conditions` | `Thread` |
| create | `user_id: UUID, title: str` | `Thread` |
| update | `thread_id: UUID, **fields` | `None` |
| logical_delete_one | `thread_id: UUID` | `None` |
| physical_delete_one | `thread_id: UUID` | `None` |

## 4. メソッド詳細

### 4.1 get_all


スレッドを全件取得する。取得仕様は共通設計方針に従う。

### 4.2 get_many


指定された条件に一致するスレッドを取得する。取得仕様は共通設計方針に従う。

### 4.3 get_one


指定された条件に一致するスレッドを1件取得する。取得仕様は共通設計方針に従う。

### 4.4 create


| 引数 | 型 | 内容 |
| --- | --- | --- |
| user_id | UUID | 投稿ユーザーID |
| title | str | スレッドタイトル |

- スレッドUUIDを生成する。
- 投稿ユーザーIDおよびタイトルを設定する。
- 作成日時と更新日時に同一の日時を設定する。
- 論理削除フラグの初期値をFalseとする。
- 登録したThreadオブジェクトを返却する。

### 4.5 update


`thread_id` は更新対象のスレッドID、`fields` は更新対象項目および更新値とする。

**更新可能項目**

| フィールド名 | 型 | 内容 |
| --- | --- | --- |
| title | str | スレッドタイトル |
| updated_dtm | datetime | 更新日時 |

上記以外の項目（投稿ユーザー、作成日時、主キー、論理削除フラグ等）は更新対象外とする。

### 4.6 logical_delete_one


- 指定されたスレッドの論理削除フラグをTrueに設定する。
- 関連レスの論理削除フラグは変更しない。
- ReplyServiceの呼び出しは行わない。

関連レスの表示可否は、親スレッドとレスそれぞれの論理削除状態を基にHandler側で判断する。

### 4.7 physical_delete_one


- 指定されたスレッドを物理削除する。
- 関連レスの物理削除にはDjango ORMのCASCADEを利用する設計とする。
- ReplyServiceの削除メソッドは呼び出さない。

## 5. トランザクション・排他制御

共通設計方針に従い、DB変更処理をトランザクション内で実行する。

| メソッド | 行ロック対象 |
| --- | --- |
| get_all / get_many / get_one | なし |
| create | 明示的な行ロックなし（DB標準のロック・制約を利用） |
| update | 対象Thread |
| logical_delete_one | 対象Thread |
| physical_delete_one | 対象Thread（関連レスの削除はORMに委ねる） |

## 6. 依存関係

| 依存先 | 利用目的 |
| --- | --- |
| Thread | Django ORMによるデータ操作 |

ReplyServiceおよびReplyモデルへの直接的な依存関係は持たない。

## 7. 実装対象外

以下のメソッドは今回の実装対象外とし、必要に応じて追加を検討する。

- `logical_delete_many`
- `logical_delete_all`
- `physical_delete_many`
- `physical_delete_all`

## 8. 設計内容の確認事項

| No. | 確認事項 | 確認時期 |
| --- | --- | --- |
| 1 | 既存Modelのフィールド名・型との整合性 | 実装時 |
| 2 | ReplyモデルのCASCADE設定 | 実装時 |


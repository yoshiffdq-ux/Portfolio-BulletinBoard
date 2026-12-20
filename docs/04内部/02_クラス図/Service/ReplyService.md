# ReplyService クラス設計書

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| 対象バージョン | Ver.2 |
| クラス名 | ReplyService |
| ファイル | `src/bbs/services/reply_service.py` |
| 責務 | レスの取得・登録・更新・削除 |

共通設計方針は [README.md](./README.md) を参照する。

## 2. クラス図

```mermaid
classDiagram
    class ReplyService {
        <<Service>>
        +get_all(order_by) list~Reply~$
        +get_many(order_by, **conditions) list~Reply~$
        +get_one(**conditions) Reply$
        +create(thread_id, user_id, content) Reply$
        +update(reply_id, **fields) None$
        +logical_delete_one(reply_id) None$
        +logical_delete_many(**conditions) None$
        +physical_delete_one(reply_id) None$
        +physical_delete_many(**conditions) None$
    }
    class Reply {
        <<Model>>
    }
    class Thread {
        <<Model>>
    }
    ReplyService ..> Reply : データ操作
    ReplyService ..> Thread : 排他制御・更新日時更新
```

`$` はstaticメソッドを表す。クラス図では引数名を示し、型・既定値はメソッド一覧に記載する。

## 3. メソッド一覧

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| get_all | `*, order_by: tuple[str, ...] = ()` | `list[Reply]` |
| get_many | `*, order_by: tuple[str, ...] = (), **conditions` | `list[Reply]` |
| get_one | `**conditions` | `Reply` |
| create | `thread_id: UUID, user_id: UUID, content: str` | `Reply` |
| update | `reply_id: UUID, **fields` | `None` |
| logical_delete_one | `reply_id: UUID` | `None` |
| logical_delete_many | `**conditions` | `None` |
| physical_delete_one | `reply_id: UUID` | `None` |
| physical_delete_many | `**conditions` | `None` |

## 4. メソッド詳細

### 4.1 get_all

レスを全件取得する。

### 4.2 get_many

指定条件に一致するレスを複数件取得する。

### 4.3 get_one

指定条件に一致するレスを1件取得する。

### 4.4 create

1. 親スレッドを取得し、行ロックする。
2. 対象スレッド内の最大レス番号を取得する（論理削除済みレスを含む）。
3. 最大レス番号＋1を採番する。レスが存在しない場合は1とする。
4. レスを登録する。
5. 親スレッドの更新日時を更新する。
6. 登録したReplyモデルを返却する。

| 自動設定項目 | 設定値 |
| --- | --- |
| reply_id | UUIDを生成 |
| number | 最大レス番号＋1（初回は1） |
| created_dtm | `timezone.now()` |
| is_deleted | `False` |

親スレッドの論理削除状態による登録制限は設けない。

### 4.5 update

対象レスの本文を更新し、親スレッドの更新日時を更新する。

| 更新可能項目 | 型 |
| --- | --- |
| content | str |

**処理手順**

1. `reply_id` から親スレッドIDを取得する（行ロックなし）。
2. 親Threadを行ロックする。
3. 対象Replyを再取得し、行ロックする。
4. 本文を更新する。
5. 親Threadの更新日時を更新する。

一連の処理を同一トランザクション内で実行する。再取得時に対象が存在しない場合は例外とする。

### 4.6 logical_delete_one

指定レスの論理削除フラグを `True` に変更する。

### 4.7 logical_delete_many

指定条件に一致するレスの論理削除フラグを `True` に変更する。

### 4.8 physical_delete_one

指定レスを物理削除する。

### 4.9 physical_delete_many

指定条件に一致するレスを物理削除する。

## 5. トランザクション・排他制御

| メソッド | ロック対象・取得順序 | トランザクション内の処理 |
| --- | --- | --- |
| get_all / get_many / get_one | なし | 参照のみ |
| create | Thread | 採番・登録・親スレッド更新 |
| update | Thread → Reply | 本文更新・親スレッド更新 |
| logical_delete_one | Reply | 単一件論理削除 |
| logical_delete_many | Reply | 複数件論理削除 |
| physical_delete_one | Reply | 単一件物理削除 |
| physical_delete_many | Reply | 複数件物理削除 |

## 6. 依存関係

| 依存先 | 利用目的 |
| --- | --- |
| Reply | レスのデータ操作 |
| Thread | 親スレッドの行ロック・更新日時更新 |

ThreadServiceには依存しない。

## 7. 親スレッドとの関係

- 新規登録・本文更新時のみ、親スレッドの `updated_dtm` を `timezone.now()` で更新する。
- 親スレッドの更新にはThreadモデルを直接使用する。
- レス削除時は親スレッドの更新日時を変更しない。
- スレッドとレスの論理削除フラグは独立して管理する。
- 親スレッドが論理削除済みでもレスの登録・更新・削除を許可する。
- スレッドの物理削除に伴うレスの削除はModelのCASCADEに従う。

## 8. 設計内容の確認事項

- 実際のModel定義と項目名・外部キー制約を照合する。
- 最大レス番号の物理削除後は、採番方式上、その番号が再利用される可能性がある。
- README.mdへの相対リンクは、個別設計書と同じディレクトリにREADME.mdがある前提とする。

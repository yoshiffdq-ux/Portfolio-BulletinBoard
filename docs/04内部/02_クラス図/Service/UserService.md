# UserService クラス設計書

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| 対象バージョン | Ver.2 |
| クラス名 | UserService |
| ファイル | `src/bbs/services/user_service.py` |
| 責務 | ユーザー情報管理・認証 |

共通設計方針は [README.md](./README.md) を参照する。

## 2. クラス図

```mermaid
classDiagram
    class UserService {
        <<Service>>
        +get_all(order_by) list~User~$
        +get_many(order_by, **conditions) list~User~$
        +get_one(**conditions) User$
        +create(user_name, password) User$
        +update(user_id, **fields) None$
        +update_password(user_id, password) None$
        +logical_delete_one(user_id) None$
        +physical_delete_one(user_id) None$
        +authenticate(user_name, password) User or None$
    }
    class User {
        <<Model>>
    }
    UserService ..> User : データ操作・認証
```

`$` はstaticメソッドを表す。クラス図では引数名を示し、型・既定値はメソッド一覧に記載する。図にはアプリケーション内のクラス間依存のみを記載する。

## 3. メソッド一覧

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| get_all | `*, order_by: tuple[str, ...] = ()` | `list[User]` |
| get_many | `*, order_by: tuple[str, ...] = (), **conditions` | `list[User]` |
| get_one | `**conditions` | `User` |
| create | `user_name: str, password: str` | `User` |
| update | `user_id: UUID, **fields` | `None` |
| update_password | `user_id: UUID, password: str` | `None` |
| logical_delete_one | `user_id: UUID` | `None` |
| physical_delete_one | `user_id: UUID` | `None` |
| authenticate | `user_name: str, password: str` | `User \| None` |

## 4. メソッド詳細

### 4.1 get_all

ユーザーを全件取得する。

### 4.2 get_many

指定条件に一致するユーザーを複数件取得する。

### 4.3 get_one

指定条件に一致するユーザーを1件取得する。

### 4.4 create

ユーザー名とパスワードを検証し、パスワードをハッシュ化して登録する。登録したUserモデルを返却する。

| 設定項目 | 設定値 |
| --- | --- |
| user_id | UUIDを生成 |
| user_name | 引数の値 |
| password | ハッシュ化した値 |
| created_dtm | `timezone.now()` |
| is_deleted | `False` |

ユーザー名は論理削除状態にかかわらず一意とする。重複はDBの一意制約で防止し、制約違反時は `IntegrityError` を伝播する。

### 4.5 update

対象ユーザーの通常の管理項目を更新する。

| 更新可能項目 | 型 |
| --- | --- |
| user_name | str |

パスワード更新は `update_password()` を使用する。

### 4.6 update_password

1. ユーザー情報に依存しない検証を行い、新しいパスワードをハッシュ化する。
2. 対象ユーザーを取得し、行ロックする。
3. ユーザー情報に依存する検証を行い、パスワードを更新する。

ユーザー情報に依存する検証は行ロック取得後の情報に基づいて実施する。現在のパスワードの照合や本人確認は本メソッドの責務に含めない。セッションは直接変更しない。

### 4.7 logical_delete_one

対象Userのみを論理削除する。Thread、Reply、Sessionは直接変更しない。

### 4.8 physical_delete_one

対象Userを物理削除する。関連データの取り扱いはModelの外部キー設定に従う。

### 4.9 authenticate

ユーザー名で対象Userを取得し、論理削除状態とパスワードを確認する。セッション操作は行わない。

| 認証結果 | 戻り値・動作 |
| --- | --- |
| 認証成功 | User |
| ユーザーが存在しない | None |
| パスワード不一致 | None |
| 論理削除済み | None |
| ユーザーが複数件存在する | 例外 |
| DB接続エラー等 | 例外 |

認証失敗理由は戻り値で区別しない。登録時のパスワード検証ルールは認証時には適用しない。

## 5. トランザクション・排他制御

共通設計方針に従う。

| メソッド名 | 明示的な行ロック対象 | トランザクション |
| --- | --- | --- |
| get_all / get_many / get_one | なし | 不要 |
| create | なし（DBのINSERT・一意制約による制御） | あり |
| update / update_password | User | あり |
| logical_delete_one / physical_delete_one | User | あり |
| authenticate | なし | 不要 |

物理削除に伴う関連データのロックは外部キー設定の確認後に整理する。

## 6. 依存関係

| 依存先 | 利用目的 |
| --- | --- |
| User | Django ORMによるデータ操作・認証 |
| Django標準のパスワード管理機能 | パスワードの検証・ハッシュ化・照合 |

SessionServiceへの直接依存は設けない。

## 7. パスワード管理・認証

| Django標準機能 | 用途 |
| --- | --- |
| `validate_password()` | 登録・変更時のパスワード検証 |
| `make_password()` | 登録・変更時のハッシュ化 |
| `check_password()` | 認証時の照合 |
| `AUTH_PASSWORD_VALIDATORS` | settings.pyでの検証ルール管理 |

平文パスワードはDBに保存しない。平文およびハッシュ値を画面・ログ・セッションへ出力しない。UserモデルをBeansに変換する際もパスワード項目を含めない。

独自のハッシュ化処理は実装しない。

## 8. 設計内容の確認事項

| 確認事項 | 確認時期 |
| --- | --- |
| Userモデルの項目名・型・一意制約・ハッシュ保存欄の長さ | Model定義との照合時 |
| ユーザー物理削除時の外部キー設定 | Model定義との照合時 |
| パスワード検証ルールおよび独自Userモデルとの適合性 | settings.py・実装時 |
| パスワード変更時の本人確認・操作権限 | Handler設計時 |
| パスワード情報の露出防止 | Beans・Handler設計時 |

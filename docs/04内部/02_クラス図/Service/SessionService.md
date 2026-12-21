# SessionService クラス設計書

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| 対象バージョン | Ver.2 |
| クラス名 | SessionService |
| ファイル | `src/bbs/services/session_service.py` |
| 責務 | セッション情報の操作・ログイン情報の管理 |
| DB操作 | なし |

共通設計方針は [README.md](./README.md) を参照する。

## 2. クラス図

```mermaid
classDiagram
    class SessionService {
        <<Service>>
        +get(session, key, default) Any$
        +set(session, key, value) None$
        +delete(session, key) None$
        +clear(session) None$
        +login(session, user_id, user_name) None$
        +logout(session) None$
        +is_logged_in(session) bool$
    }
    class SessionBase
    SessionService ..> SessionBase : 利用
```

`$` はstaticメソッドを表す。クラス図では引数名を示し、型・既定値はメソッド一覧に記載する。

## 3. メソッド一覧

全メソッドの第1引数は `session: SessionBase` とする。

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| get | `session: SessionBase, key: str, default: Any = None` | `Any` |
| set | `session: SessionBase, key: str, value: Any` | `None` |
| delete | `session: SessionBase, key: str` | `None` |
| clear | `session: SessionBase` | `None` |
| login | `session: SessionBase, user_id: UUID, user_name: str` | `None` |
| logout | `session: SessionBase` | `None` |
| is_logged_in | `session: SessionBase` | `bool` |

## 4. メソッド詳細

### 4.1 get

`session.get(key, default)` により値を取得する。キーが存在しない場合はdefaultを返す。

### 4.2 set

`session[key] = value` により登録・更新する。キーが存在しない場合は新規登録する。

### 4.3 delete

`session.pop(key, None)` により指定キーを削除する。キーが存在しない場合も正常終了とする。

### 4.4 clear

`session.clear()` により全セッション情報を削除する。セッションキー自体は破棄しない。情報が存在しない場合も正常終了とする。

### 4.5 login

UserServiceによる認証が完了していることを前提とする。SessionServiceでは認証を行わない。

1. `session.cycle_key()` によりセッションキーを再生成する（セッション固定攻撃対策）。
2. `session["user_id"] = str(user_id)` によりユーザーIDを保存する。
3. `session["user_name"] = user_name` によりユーザー名を保存する。

既存のセッション情報は維持する。

### 4.6 logout

`session.flush()` により全セッション情報と現在のセッションキーを破棄する。未ログイン状態でも正常終了とする。

### 4.7 is_logged_in

`session.get("user_id") is not None` によりセッション上のログイン状態を確認する。

| 状態 | 戻り値 |
| --- | --- |
| user_idが存在し、Noneではない | True |
| user_idが存在しない、またはNone | False |

DBへの問い合わせ、ユーザーの存在確認、論理削除状態の確認、再認証は行わない。最終的なログイン状態はHandlerが判断する。

## 5. トランザクション・排他制御

DB操作を行わないため、DBトランザクションおよび行ロックは使用しない。

同一セッションへの同時更新による上書きに対して独自の排他制御は行わない。

## 6. 依存関係

```mermaid
flowchart TD
    H[Handler] --> S[SessionService]
    H --> U[UserService]
    S --> D[Django SessionBase]
    D --> F[(セッションファイル)]
    U --> M[User Model]
    M --> DB[(PostgreSQL)]
```

SessionServiceはUserService、Userモデル、HttpRequestに直接依存しない。具体的なセッション保存方式には依存せず、SessionBaseを通じて操作する。

## 7. ログイン情報

| キー | 保存時の型 | 内容 |
| --- | --- | --- |
| user_id | str | ユーザーUUIDを文字列化したもの |
| user_name | str | ユーザー名 |

パスワード、論理削除フラグ、ログイン状態フラグは保存しない。

## 8. ログイン状態の管理

SessionServiceはセッション情報の確認、UserServiceはDB上のユーザー情報取得・認証、Handlerは最終的なログイン状態の判断を担当する。

| ユーザー情報の変更・状態 | 既存セッションへの対応 |
| --- | --- |
| ユーザー名変更 | 維持し、セッション内のユーザー名を更新 |
| パスワード変更 | 維持 |
| ユーザー論理削除 | 破棄 |
| ユーザー物理削除 | 破棄 |
| DB接続エラー | 維持し、システム異常として処理 |

上記の対応はHandlerによるDB上のユーザー情報確認時に行う。ユーザー削除時に全既存セッションを即時破棄する処理は行わない。

## 9. セッション管理方針

| 項目 | 方針 |
| --- | --- |
| 保存方式 | file方式（Webサーバー側） |
| 有効期限 | Django標準（14日間） |
| セッションキー生成 | Django標準 |
| Cookie管理 | Django標準 |
| シリアライザー | Django標準（JSON） |
| リクエストごとの保存 | Django標準（False） |
| 保存処理 | SessionMiddlewareに委任 |
| 期限切れファイルの削除 | `clearsessions` コマンド |

`settings.py` の設定方針は以下のとおりとする。

```python
SESSION_ENGINE = "django.contrib.sessions.backends.file"
```

SessionServiceから明示的な `session.save()` は行わない。ただし、`cycle_key()` や `flush()` に伴うDjango内部の保存・削除処理は標準動作に従う。

保存する値はJSONでシリアライズ可能なものとする。

### 9.1 保存時の例外処理

SessionMiddlewareによるレスポンス処理時の保存例外はHandlerの処理範囲外となるため、Django標準の例外処理に従う。

## 10. 設計内容の確認事項

- 現行の `settings.py` との整合性は実装時に確認する。

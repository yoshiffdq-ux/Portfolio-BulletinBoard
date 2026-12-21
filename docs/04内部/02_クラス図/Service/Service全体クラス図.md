# Service全体クラス図

対象：Ver.2。共通設計方針は [README.md](./README.md) を参照する。

```mermaid
classDiagram
    direction TB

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

    class Thread {
        <<Model>>
    }

    class Reply {
        <<Model>>
    }

    class User {
        <<Model>>
    }

    class SessionBase {
        <<Django>>
    }

    ThreadService ..> Thread : CRUD
    ReplyService ..> Reply : データ操作
    ReplyService ..> Thread : 排他制御・更新日時更新
    UserService ..> User : データ操作・認証
    SessionService ..> SessionBase : 利用
```

- `+`：public
- 下線：static
- 破線矢印：依存関係

Service間の直接依存は設けない。Modelの属性・関連およびHandler・Beansは対象外とする。Django標準のパスワード管理関数への依存はUserService個別設計書を参照する。

# ReplyBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ReplyBean |
| 分類 | データ単位のBean |
| 配置先 | `src/bbs/beans/reply_bean.py` |
| 責務 | レス1件分の表示・操作情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| reply_id | `UUID` | 必須 | レスUUID |
| number | `int` | 必須 | レス番号 |
| user_name | `str` | 必須 | 投稿者表示名 |
| content | `str` | 必須 | 投稿内容 |
| created_dtm | `datetime` | 必須 | 作成日時 |
| is_deleted | `bool` | 必須 | 論理削除状態 |

## 3. クラス図

```mermaid
classDiagram
    class ReplyBean {
        <<dataclass>>
        +UUID reply_id
        +int number
        +str user_name
        +str content
        +datetime created_dtm
        +bool is_deleted
        +from_model(Reply reply) ReplyBean$
        +from_models(list~Reply~ replies) list~ReplyBean~$
    }
    ReplyBean ..> Reply : 属性抽出
```

## 4. メソッド設計

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| from_model | `reply: Reply` | `ReplyBean` |
| from_models | `replies: list[Reply]` | `list[ReplyBean]` |

両メソッドはpublicのclassmethodとする。from_modelsはfrom_modelを各要素に適用する。

### 属性変換対応

| Bean属性 | Model属性 |
| --- | --- |
| reply_id | `reply.reply_id` |
| number | `reply.number` |
| user_name | `reply.user.user_name` |
| content | `reply.content` |
| created_dtm | `reply.created_dtm` |
| is_deleted | `reply.is_deleted` |

## 5. 固有設計方針

削除済みレスも番号を維持する。Handlerが削除済みレスの投稿内容・ユーザー名を空文字にし、Templateは削除表示に切り替える。関連UserはServiceで事前取得する（FIX-002）。

## 6. 依存関係

- Reply

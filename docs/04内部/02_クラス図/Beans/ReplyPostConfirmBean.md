# ReplyPostConfirmBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ReplyPostConfirmBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/reply_post_confirm_bean.py` |
| 責務 | レス投稿確認画面（SCR-06）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| thread_id | `UUID` | 必須 | 対象スレッドUUID |
| content | `str` | 必須 | 投稿内容 |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |

## 3. クラス図

```mermaid
classDiagram
    class ReplyPostConfirmBean {
        <<dataclass>>
        +HeaderBean header
        +UUID thread_id
        +str content
        +ErrorDialogBean error_dialog
    }
    ReplyPostConfirmBean *-- "1" HeaderBean
    ReplyPostConfirmBean *-- "1" ErrorDialogBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

thread_idとcontentをhidden・POSTで引き継ぐ。取消・登録失敗時は入力値を維持してレス一覧へ戻る。Handlerが対象UUIDと入力値を再検証する。投稿者UUIDはセッションから取得する。

## 6. 依存関係

- HeaderBean
- ErrorDialogBean

## 7. Template参照

コンテキストキーは `bean` とする。

```django
{{ bean.thread_id }}
{{ bean.content }}
{{ bean.header.user_name }}
{{ bean.error_dialog.message }}
```

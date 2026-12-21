# ReplyListBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ReplyListBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/reply_list_bean.py` |
| 責務 | レス一覧画面（SCR-03）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| thread_id | `UUID` | 必須 | 対象スレッドUUID |
| thread_title | `str` | `""` | スレッドタイトル |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |
| replies | `list[ReplyBean]` | `field(default_factory=list)` | レス一覧 |
| content | `str` | `""` | 投稿入力内容 |

## 3. クラス図

```mermaid
classDiagram
    class ReplyListBean {
        <<dataclass>>
        +HeaderBean header
        +UUID thread_id
        +str thread_title
        +ErrorDialogBean error_dialog
        +list~ReplyBean~ replies
        +str content
    }
    ReplyListBean *-- "1" HeaderBean
    ReplyListBean *-- "1" ErrorDialogBean
    ReplyListBean *-- "0..*" ReplyBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

有効な対象スレッドのレス一覧を保持する。0件は正常とする。取得失敗時は空リストとエラー情報を保持する。投稿エラー・確認取消時はcontentを維持し、成功時はクリアする。確認画面から戻る際は一覧を再取得する。

## 6. 依存関係

- HeaderBean
- ErrorDialogBean
- ReplyBean

## 7. Template参照

コンテキストキーは `bean` とする。

```django
{{ bean.thread_id }}
{{ bean.thread_title }}
{{ bean.content }}
{{ bean.header.user_name }}
{{ bean.error_dialog.message }}
```

# ThreadPostBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ThreadPostBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/thread_post_bean.py` |
| 責務 | スレッド投稿画面（SCR-04）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |
| title | `str` | `""` | スレッドタイトル |
| content | `str` | `""` | 投稿入力内容 |

## 3. クラス図

```mermaid
classDiagram
    class ThreadPostBean {
        <<dataclass>>
        +HeaderBean header
        +ErrorDialogBean error_dialog
        +str title
        +str content
    }
    ThreadPostBean *-- "1" HeaderBean
    ThreadPostBean *-- "1" ErrorDialogBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

初期表示は空文字。入力エラー・確認取消・登録失敗時はタイトルと内容を維持する。投稿者UUIDは保持しない。

## 6. 依存関係

- HeaderBean
- ErrorDialogBean

## 7. Template参照

コンテキストキーは `bean` とする。

```django
{{ bean.title }}
{{ bean.content }}
{{ bean.header.user_name }}
{{ bean.error_dialog.message }}
```

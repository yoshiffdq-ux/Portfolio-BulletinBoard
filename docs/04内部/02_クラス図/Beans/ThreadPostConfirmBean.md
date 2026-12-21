# ThreadPostConfirmBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ThreadPostConfirmBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/thread_post_confirm_bean.py` |
| 責務 | スレッド投稿確認画面（SCR-05）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| title | `str` | 必須 | スレッドタイトル |
| content | `str` | 必須 | 投稿内容 |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |

## 3. クラス図

```mermaid
classDiagram
    class ThreadPostConfirmBean {
        <<dataclass>>
        +HeaderBean header
        +str title
        +str content
        +ErrorDialogBean error_dialog
    }
    ThreadPostConfirmBean *-- "1" HeaderBean
    ThreadPostConfirmBean *-- "1" ErrorDialogBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

タイトルと内容を表示し、hidden・POSTで引き継ぐ。取消・登録失敗時は入力値を維持して投稿画面へ戻る。登録時の再検証はHandlerが担当する。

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

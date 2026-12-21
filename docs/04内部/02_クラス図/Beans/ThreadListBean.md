# ThreadListBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ThreadListBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/thread_list_bean.py` |
| 責務 | スレッド一覧画面（SCR-02）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |
| threads | `list[ThreadBean]` | `field(default_factory=list)` | スレッド一覧 |

## 3. クラス図

```mermaid
classDiagram
    class ThreadListBean {
        <<dataclass>>
        +HeaderBean header
        +ErrorDialogBean error_dialog
        +list~ThreadBean~ threads
    }
    ThreadListBean *-- "1" HeaderBean
    ThreadListBean *-- "1" ErrorDialogBean
    ThreadListBean *-- "0..*" ThreadBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

0件は正常とする。取得失敗時は空リストとエラー情報を保持する。Handlerが有効なスレッドを取得しThreadBeanへ変換する。

## 6. 依存関係

- HeaderBean
- ErrorDialogBean
- ThreadBean

## 7. Template参照

コンテキストキーは `bean` とする。

```django
{{ bean.header.user_name }}
{{ bean.error_dialog.message }}

{% for thread in bean.threads %}
    {{ thread.thread_id }}
    {{ thread.title }}
    {{ thread.updated_dtm }}
{% endfor %}
```

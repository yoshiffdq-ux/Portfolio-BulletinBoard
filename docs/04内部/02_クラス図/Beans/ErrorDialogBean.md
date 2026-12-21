# ErrorDialogBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ErrorDialogBean |
| 分類 | 共有Bean |
| 配置先 | `src/bbs/beans/error_dialog_bean.py` |
| 責務 | エラーダイヤログ情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| message | `str` | `""` | エラーメッセージ |
| is_error | `bool` | `False` | エラー表示有無 |

## 3. クラス図

```mermaid
classDiagram
    class ErrorDialogBean {
        <<dataclass>>
        +str message
        +bool is_error
    }
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

Handlerがメッセージと表示有無を設定する。例外オブジェクトは保持しない。

## 6. 依存関係

アプリケーション内の他クラスへの依存なし。

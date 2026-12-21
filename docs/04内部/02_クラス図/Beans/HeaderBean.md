# HeaderBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | HeaderBean |
| 分類 | 共有Bean |
| 配置先 | `src/bbs/beans/header_bean.py` |
| 責務 | 共有ヘッダー情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| user_name | `str` | `""` | 表示ユーザー名 |
| is_logged_in | `bool` | `False` | ログイン状態 |

## 3. クラス図

```mermaid
classDiagram
    class HeaderBean {
        <<dataclass>>
        +str user_name
        +bool is_logged_in
    }
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

Handlerがログイン状態を判定する。ユーザーUUID・ログインID・パスワードは保持しない。

## 6. 依存関係

アプリケーション内の他クラスへの依存なし。

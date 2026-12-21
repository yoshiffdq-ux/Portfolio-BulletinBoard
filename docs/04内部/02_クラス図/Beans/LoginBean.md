# LoginBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | LoginBean |
| 分類 | 画面単位のBean |
| 配置先 | `src/bbs/beans/login_bean.py` |
| 責務 | ログイン画面（SCR-01）の情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| header | `HeaderBean` | 必須 | 共有ヘッダー情報 |
| error_dialog | `ErrorDialogBean` | `field(default_factory=ErrorDialogBean)` | エラー情報 |

## 3. クラス図

```mermaid
classDiagram
    class LoginBean {
        <<dataclass>>
        +HeaderBean header
        +ErrorDialogBean error_dialog
    }
    LoginBean *-- "1" HeaderBean
    LoginBean *-- "1" ErrorDialogBean
```

## 4. メソッド設計

独自メソッドなし。

## 5. 固有設計方針

初期表示・認証失敗時ともログインIDとパスワードを保持しない。認証失敗時はエラー情報を設定する。

## 6. 依存関係

- HeaderBean
- ErrorDialogBean

## 7. Template参照

コンテキストキーは `bean` とする。

```django
{{ bean.header.user_name }}
{{ bean.error_dialog.message }}
```

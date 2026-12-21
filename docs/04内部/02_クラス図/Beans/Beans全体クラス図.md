# Beans全体クラス図

Ver.2

## 1. 概要

Beans全10クラスの属性、メソッド、コンポジションおよびModelへの依存関係を示す。
共通設計方針および個別クラス設計書に基づく。

## 2. 全体クラス図

```mermaid
classDiagram
    direction TB
    namespace ScreenBeans {
        class LoginBean {
            <<dataclass>>
            +HeaderBean header
            +ErrorDialogBean error_dialog
        }
        class ThreadListBean {
            <<dataclass>>
            +HeaderBean header
            +ErrorDialogBean error_dialog
            +list~ThreadBean~ threads
        }
        class ReplyListBean {
            <<dataclass>>
            +HeaderBean header
            +UUID thread_id
            +str thread_title
            +ErrorDialogBean error_dialog
            +list~ReplyBean~ replies
            +str content
        }
        class ThreadPostBean {
            <<dataclass>>
            +HeaderBean header
            +ErrorDialogBean error_dialog
            +str title
            +str content
        }
        class ThreadPostConfirmBean {
            <<dataclass>>
            +HeaderBean header
            +str title
            +str content
            +ErrorDialogBean error_dialog
        }
        class ReplyPostConfirmBean {
            <<dataclass>>
            +HeaderBean header
            +UUID thread_id
            +str content
            +ErrorDialogBean error_dialog
        }
    }
    namespace SharedBeans {
        class HeaderBean {
            <<dataclass>>
            +str user_name
            +bool is_logged_in
        }
        class ErrorDialogBean {
            <<dataclass>>
            +str message
            +bool is_error
        }
    }
    namespace DataBeans {
        class ThreadBean {
            <<dataclass>>
            +UUID thread_id
            +str title
            +datetime updated_dtm
            +from_model(Thread thread) ThreadBean$
            +from_models(list~Thread~ threads) list~ThreadBean~$
        }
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
    }
    namespace Models {
        class Thread {
            <<Model>>
        }
        class Reply {
            <<Model>>
        }
    }
    LoginBean *-- "1" HeaderBean
    LoginBean *-- "1" ErrorDialogBean
    ThreadListBean *-- "1" HeaderBean
    ThreadListBean *-- "1" ErrorDialogBean
    ThreadListBean *-- "0..*" ThreadBean
    ReplyListBean *-- "1" HeaderBean
    ReplyListBean *-- "1" ErrorDialogBean
    ReplyListBean *-- "0..*" ReplyBean
    ThreadPostBean *-- "1" HeaderBean
    ThreadPostBean *-- "1" ErrorDialogBean
    ThreadPostConfirmBean *-- "1" HeaderBean
    ThreadPostConfirmBean *-- "1" ErrorDialogBean
    ReplyPostConfirmBean *-- "1" HeaderBean
    ReplyPostConfirmBean *-- "1" ErrorDialogBean
    ThreadBean ..> Thread : from_model
    ReplyBean ..> Reply : from_model
```

## 3. クラス構成

| 分類 | クラス数 | 属性数 | 独自メソッド数 |
| --- | ---: | ---: | ---: |
| 共有Bean | 2 | 4 | 0 |
| データ単位のBean | 2 | 9 | 4 |
| 画面単位のBean | 6 | 23 | 0 |
| **合計** | **10** | **36** | **4** |

※dataclassによって自動生成されるメソッドは集計対象外とする。

## 4. クラス図の表記

| 表記 | 意味 |
| --- | --- |
| `+` | public |
| `*--` | コンポジション |
| `..>` | 依存関係 |
| `1` | 1インスタンスを保持 |
| `0..*` | 0件以上のインスタンスを保持 |
| `$` | クラスレベルのメソッド（Pythonでは `@classmethod`） |
| `<<dataclass>>` | dataclassによるクラス定義 |
| `<<Model>>` | DjangoのModel |

## 5. 補足

- 全画面単位のBeanはHeaderBeanとErrorDialogBeanを保持する。
- データ単位のBeanのみModelに依存し、必要な属性を抽出する。
- 独自の継承関係は定義しない。
- namespaceは図上の分類であり、実際のフォルダ分割を示すものではない。
- Modelの内部属性、HandlerおよびServiceのクラス定義は本図の対象外とする。

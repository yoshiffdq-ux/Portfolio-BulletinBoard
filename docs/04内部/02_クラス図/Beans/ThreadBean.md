# ThreadBean クラス設計書

Ver.2

共通規則：[README](../README.md)「4.2 Beans共通設計方針」参照。

## 1. クラス概要

| 項目 | 内容 |
| --- | --- |
| クラス名 | ThreadBean |
| 分類 | データ単位のBean |
| 配置先 | `src/bbs/beans/thread_bean.py` |
| 責務 | スレッド1件分の表示・操作情報を保持する。 |
| クラス定義 | dataclass |

## 2. 属性一覧

| 属性名 | 型 | 初期値 | 説明 |
| --- | --- | --- | --- |
| thread_id | `UUID` | 必須 | 対象スレッドUUID |
| title | `str` | 必須 | スレッドタイトル |
| updated_dtm | `datetime` | 必須 | 更新日時 |

## 3. クラス図

```mermaid
classDiagram
    class ThreadBean {
        <<dataclass>>
        +UUID thread_id
        +str title
        +datetime updated_dtm
        +from_model(Thread thread) ThreadBean$
        +from_models(list~Thread~ threads) list~ThreadBean~$
    }
    ThreadBean ..> Thread : 属性抽出
```

## 4. メソッド設計

| メソッド名 | 引数 | 戻り値 |
| --- | --- | --- |
| from_model | `thread: Thread` | `ThreadBean` |
| from_models | `threads: list[Thread]` | `list[ThreadBean]` |

両メソッドはpublicのclassmethodとする。from_modelsはfrom_modelを各要素に適用する。

### 属性変換対応

| Bean属性 | Model属性 |
| --- | --- |
| thread_id | `thread.thread_id` |
| title | `thread.title` |
| updated_dtm | `thread.updated_dtm` |

## 5. 固有設計方針

論理削除済みスレッドの除外と取得順序の指定はHandler側で行う。

## 6. 依存関係

- Thread

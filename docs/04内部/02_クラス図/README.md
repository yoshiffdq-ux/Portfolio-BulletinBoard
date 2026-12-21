# クラス設計

## 1. 概要

本書では、Ver.2における掲示板アプリケーションのクラス構成および設計方針を定義する。

各処理の責務を明確にし、保守性・再利用性・拡張性を向上させることを目的として、アプリケーションを役割ごとに分割する。

## 2. アプリケーション全体構成

![アプリケーション全体構成図](./image/アプリケーション全体構成図.svg)

アプリケーションは、以下の役割に分けて構成する。

| 構成 | 役割 |
| --- | --- |
| urls | URLによるリクエストの振り分け |
| views | GET・POSTの判定およびHandlerの呼び出し |
| Handler | 画面・リクエスト単位の処理 |
| Service | 機能単位の処理 |
| Beans | 画面表示に必要なデータの保持 |
| Model | データモデルの定義 |
| Template | 画面表示 |

### 2.1 Handler

画面・リクエスト単位でクラスを作成する。

Viewから処理を受け取り、必要に応じて各Serviceを呼び出す。

また、画面表示に必要な情報をBeansに格納し、レスポンスを返却する。

### 2.2 Service

機能単位でクラスを作成する。

スレッドやレスの閲覧・投稿・削除、セッション管理などの処理を担当する。

機能単位で処理を集約することで、複数のHandlerから同一の処理を利用できる構成とする。

### 2.3 Beans

画面単位でデータ保持用のクラスを作成する。

画面表示に必要な情報のみを保持し、不要な情報を画面側に渡さない構成とする。

Modelのインスタンスは直接Templateに渡さず、必要な情報をBeansに格納して渡すものとする。

### 2.4 クラス設計方針

Ver.2では、各クラスの責務を明確に分離することを優先する。

独自の継承、抽象クラスおよびインターフェースについては、
現段階では導入しないものとする。

共通処理については、機能単位でクラスを作成し、
各クラスから利用することで共通化を図る。

なお、Django標準のモデルクラスなど、
フレームワークが提供する継承関係については維持する。

今後の機能拡張に伴い必要性が生じた場合は、
継承やインターフェースの導入を再検討する。

## 3. ファイル構成

アプリケーションは、各処理の役割に応じてディレクトリを分割する。

以下に代表的なファイル構成を示す。

```plaintext
src/
├─ .venv/
├─ bbs/
│  ├─ beans/
│  │  ├─ thread_list_bean.py
│  │  ├─ reply_list_bean.py
│  │  └─ ...
│  ├─ handlers/
│  │  ├─ thread_list_handler.py
│  │  ├─ reply_list_handler.py
│  │  └─ ...
│  ├─ migrations/
│  │  └─ ...
│  ├─ services/
│  │  ├─ thread_service.py
│  │  ├─ reply_service.py
│  │  └─ ...
│  ├─ static/
│  │  ├─ css/
│  │  │  └─ ...
│  │  └─ js/
│  │     └─ ...
│  ├─ templates/
│  │  ├─ thread.html
│  │  ├─ reply.html
│  │  └─ ...
│  ├─ models.py
│  ├─ urls.py
│  ├─ views.py
│  └─ ...
├─ config/
│  └─ ...
├─ manage.py
└─ ...
```

上記はスレッド機能およびレス機能を例とした構成である。

各ディレクトリ内の詳細なファイル構成については、Ver.2の詳細設計および実装時に決定する。

## 4. 共通設計方針

### 4.1 Service共通設計方針

<details>
<summary>Service共通設計方針の詳細</summary>

以下のうちDB操作に関する方針はThreadService、ReplyService、UserServiceを対象とする。SessionService固有の操作・保存方式は個別設計書に定義する。

#### 4.1.1 メソッド命名規則

| メソッド名 | 処理内容 |
| --- | --- |
| `get_all` | 全件取得 |
| `get_many` | 条件に一致する複数件の取得 |
| `get_one` | 条件に一致する1件の取得 |
| `create` | 新規登録 |
| `update` | 更新 |
| `logical_delete_all` | 全件論理削除 |
| `logical_delete_many` | 条件に一致する複数件の論理削除 |
| `logical_delete_one` | 1件の論理削除 |
| `physical_delete_all` | 全件物理削除 |
| `physical_delete_many` | 条件に一致する複数件の物理削除 |
| `physical_delete_one` | 1件の物理削除 |

各Serviceの責務に応じて必要なメソッドのみを実装する。認証やセッション操作などの固有メソッドは処理内容に応じて命名する。

#### 4.1.2 メソッドの可視性・種類

| 項目 | 方針 |
| --- | --- |
| 可視性 | public |
| メソッドの種類 | staticmethod |
| インスタンス属性 | 保持しない |
| コンストラクタ | 独自に定義しない |
| 継承・インターフェース | 使用しない |

Serviceはインスタンスごとの状態を保持せず、必要な情報を引数として受け取る。

#### 4.1.3 引数・戻り値

引数および戻り値には原則として型ヒントを記載する。

| 処理 | 戻り値 |
| --- | --- |
| 全件・複数件取得 | `list[Model]` |
| 1件取得・新規登録 | `Model` |
| 更新・論理削除・物理削除 | `None` |

QuerySetを直接返却せず、Service内で取得処理を完了させる。Beansへの変換はHandler側の責務とする。認証やセッション操作などの戻り値は個別設計書に定義する。

#### 4.1.4 データ取得・取得順序

| メソッド | 取得対象 | 0件の場合 | 複数件の場合 |
| --- | --- | --- | --- |
| `get_all` | 全件 | 空リスト | リストを返却 |
| `get_many` | 条件に一致するデータ | 空リスト | リストを返却 |
| `get_one` | 条件に一致する1件 | 例外 | 例外 |

論理削除済みデータも取得対象に含める。除外する場合は呼び出し元から取得条件を指定する。

共通メソッド定義（Modelは具体的なModelクラスに置き換える）：

```python
get_all(*, order_by: tuple[str, ...] = ()) -> list[Model]
get_many(*, order_by: tuple[str, ...] = (), **conditions) -> list[Model]
get_one(**conditions) -> Model
```

| 取得順序の指定例 | 内容 |
| --- | --- |
| `("number",)` | 昇順 |
| `("-number",)` | 降順 |
| `("created_dtm", "number")` | 複数項目による並び替え |
| `()` | 明示的な取得順序の指定なし |

取得順序が未指定の場合はModelおよびDjango ORMの標準動作に従う。検索条件および取得順序はDjango ORMの仕様に従い、画面から受け取った値をそのまま使用せず、Handler側で必要な条件を組み立てる。

#### 4.1.5 データ登録・更新

新規登録に必要な情報は引数として受け取り、UUID、作成日時、論理削除フラグなどのシステム管理項目は原則としてService側で設定する。

更新対象は主キーで特定し、`**fields` により複数項目の同時更新を可能とする。

```python
update(target_id: UUID, **fields) -> None
```

更新可能な項目は個別設計書に定義する。更新項目が未指定の場合や更新対象外の項目が指定された場合は例外とする。主キーおよび論理削除フラグは通常の更新メソッドで変更しない。

単一件更新時に対象データが存在しない場合は、例外を送出する。

#### 4.1.6 論理削除・物理削除

論理削除は対象データの論理削除フラグのみを更新し、関連データの論理削除フラグは変更しない。

スレッドの論理削除時の例：

| 対象 | 削除前 | 削除後 |
| --- | --- | --- |
| Thread | False | True |
| Reply 1 | False | False |
| Reply 2 | True | True |

レスの表示には親スレッドとレス自身の両方が論理削除されていないことを必要とし、表示可否はHandler側で判断する。

物理削除は対象データをDBから削除する。関連データの取り扱いはModelの外部キーの `on_delete` に従う。

| 条件 | 処理結果 |
| --- | --- |
| 1件削除時に対象が存在しない | 例外 |
| 複数件削除時に対象が存在しない | 正常終了 |
| 複数件削除時に条件指定がない | `ValueError` |
| 論理削除済みデータの再論理削除 | 正常終了・変更なし |
| 論理削除済みデータの物理削除 | 削除可能 |

全件削除は専用メソッドとして区別し、条件指定漏れによる意図しない全件削除を防止する。

#### 4.1.7 例外処理

Serviceでは原則として例外を握りつぶさず、Handlerに伝播させる。独自の例外クラスは作成せず、PythonおよびDjango標準の例外を使用する。

| 例外クラス | 主な発生要因 |
| --- | --- |
| `ObjectDoesNotExist` | 対象データが存在しない |
| `MultipleObjectsReturned` | 1件取得時に複数件存在する |
| `FieldError` | 不正な検索項目などの指定 |
| `ValidationError` | データの検証エラー |
| `ValueError` | 不正な引数・値の指定 |
| `TypeError` | 不正な型・引数の指定 |
| `IntegrityError` | DB制約違反 |
| `OperationalError` | DB接続・操作異常 |
| `DatabaseError` | その他のDB異常 |

Handlerは例外に応じてエラーメッセージの設定やログ出力を行う。必要な入力値検証はService内で明示的に行う。SessionMiddlewareによる保存時の例外はHandlerの処理範囲外とする。

#### 4.1.8 トランザクション管理

DB変更処理はDjangoの `transaction.atomic()` を使用する。

| 処理 | トランザクション管理 |
| --- | --- |
| データ取得・認証 | 不要 |
| 新規登録・更新 | 必要 |
| 論理削除・物理削除 | 必要 |
| セッション操作 | 不要 |

複数のDB変更を伴う処理は同一トランザクション内で実行する。例外がトランザクションの外へ伝播した場合はロールバックする。入れ子の場合はDjango標準の動作に従い、内部のトランザクションのみで独立したコミットは行わない。

#### 4.1.9 排他制御

DBの既存データに対する変更処理では、原則として `select_for_update()` による行ロックを行う。

| 処理 | 排他制御 |
| --- | --- |
| データ取得・認証 | 行ロックなし |
| 新規登録 | DB標準のロック・制約を利用 |
| 更新・論理削除・物理削除 | 対象データの行ロック |
| セッション操作 | 独自の排他制御なし |

- 親データ、子データの順番でロックを取得する。
- 同一Modelの複数データは主キー順など統一された順番でロックを取得する。
- トランザクションの処理時間を必要以上に長くしない。
- 新規登録時に既存データを参照して採番や更新を行う場合は、必要に応じて既存データの行ロックを取得する。

具体的なロック対象および取得順序は個別設計書に定義する。

</details>

## 4.2 Beans共通設計方針

<details>
<summary>Beans共通設計方針の詳細</summary>

### 4.2.1 責務

Beansは、Templateで使用する表示情報および画面操作に必要な情報を保持するクラスとする。

| Beansが担当する処理 | Beansが担当しない処理 |
| --- | --- |
| 表示情報の保持 | DBアクセス |
| 画面操作情報の保持 | Serviceの呼び出し |
| Modelからの属性抽出 | 業務ロジック |
| 複数のBeanによるデータ構成 | 入力値の検証 |
| 入力情報の保持 | ログイン・権限判定 |
| Handlerによる判定結果の保持 | セッション管理 |
| 単純なデータ変換 | 画面遷移・レスポンス生成 |

BeansはHandlerからTemplateへ情報を受け渡すために使用し、リクエストをまたいだデータの永続的な保持は行わない。

### 4.2.2 クラス分類・命名規則

Beansを以下の3種類に分類する。

| 分類 | 責務 |
| --- | --- |
| 共有Bean | 複数画面で共通する情報の保持 |
| データ単位のBean | データ1件分の表示・操作情報の保持 |
| 画面単位のBean | 画面全体の表示・操作情報の保持 |

クラス構成は以下のとおりとする。

| 分類 | クラス名 | 用途 |
| --- | --- | --- |
| 共有Bean | HeaderBean | 共有ヘッダー情報 |
| 共有Bean | ErrorDialogBean | エラーダイヤログ情報 |
| データ単位のBean | ThreadBean | スレッド1件分の情報 |
| データ単位のBean | ReplyBean | レス1件分の情報 |
| 画面単位のBean | LoginBean | ログイン画面 |
| 画面単位のBean | ThreadListBean | スレッド一覧画面 |
| 画面単位のBean | ReplyListBean | レス一覧画面 |
| 画面単位のBean | ThreadPostBean | スレッド投稿画面 |
| 画面単位のBean | ThreadPostConfirmBean | スレッド投稿確認画面 |
| 画面単位のBean | ReplyPostConfirmBean | レス投稿確認画面 |

命名規則は以下のとおりとする。

| 項目 | 規則 | 例 |
| --- | --- | --- |
| クラス名 | PascalCase＋Bean | ThreadListBean |
| ファイル名 | snake_case＋_bean.py | thread_list_bean.py |
| 属性名 | snake_case | thread_id |
| メソッド名 | snake_case | from_model |
| 配置先 | src/bbs/beans/ | ― |
| ファイル構成 | 1ファイル1クラス | ― |

### 4.2.3 クラス定義

- Python標準の `@dataclass` を使用する。
- 独自の継承関係を定義しない。
- 抽象クラスおよびインターフェースを定義しない。
- 複数のBeanを組み合わせる場合はコンポジションを使用する。
- `frozen=True` は使用せず、属性の変更を可能とする。
- 画面単位のBeanはHeaderBeanおよびErrorDialogBeanを保持する。

### 4.2.4 属性設計

属性の共通設計方針は以下のとおりとする。

| 項目 | 設計方針 |
| --- | --- |
| 可視性 | public |
| 型ヒント | 全属性に定義する |
| getter・setter | 定義しない |
| UUID | UUID型を維持する |
| 日時 | datetime型を維持する |
| 必須属性 | 初期値を設定しない |
| 任意属性 | 適切な初期値を設定する |
| リストの初期値 | `field(default_factory=list)` |
| Beanの初期値 | `field(default_factory=対象クラス)` |
| Modelインスタンス | 保持しない |
| QuerySet | 保持しない |

Modelから取得した値については、原則として元のデータ型を維持する。

表示形式に合わせた文字列への変換などは、必要に応じてTemplate側で行う。

Modelに存在しない属性についても、画面表示や画面操作に必要な場合は定義可能とする。

ただし、表示可否や権限などの判定はHandlerが行い、Beansはその判定結果のみを保持する。

また、画面表示や画面操作に不要な情報は保持しない。

### 4.2.5 インスタンス生成

dataclassによって自動生成されるコンストラクタを使用する。

独自の `__init__()` は定義しない。

画面単位のBeanの生成および各Beanの組み合わせはHandlerが担当する。

#### インスタンス生成例

```python
thread_list_bean = ThreadListBean(
    header=header_bean,
    threads=thread_beans
)
```

型ヒントによる実行時の型検証は行われないため、適切な型の値を設定する責任は呼び出し元が持つ。

### 4.2.6 データ変換

ModelからBeanへの変換が必要なデータ単位のBeanには、以下のメソッドを定義する。

| メソッド名 | 可視性 | 種類 | 引数 | 戻り値 |
| --- | --- | --- | --- | --- |
| from_model | public | classmethod | Model | Bean |
| from_models | public | classmethod | list[Model] | list[Bean] |

#### データ変換の共通規則

- Modelから必要な属性のみを抽出する。
- 原則として元のデータ型を維持する。
- from_modelsはfrom_modelを使用して変換する。
- 空リストを受け取った場合は空リストを返す。
- データの並び替えや絞り込みを行わない。
- BeanからModelへの逆変換は定義しない。
- 独立したMapperクラスは定義しない。
- データ変換時にDBアクセスを行わない。

関連Modelの属性を使用する場合は、Service側で必要な関連データを事前取得し、Beanへの変換時に追加のDBアクセスが発生しないようにする。

#### データ変換例

```python
@dataclass
class ThreadBean:
    thread_id: UUID
    title: str
    updated_dtm: datetime

    @classmethod
    def from_model(cls, thread: Thread) -> "ThreadBean":
        return cls(
            thread_id=thread.thread_id,
            title=thread.title,
            updated_dtm=thread.updated_dtm
        )

    @classmethod
    def from_models(
        cls,
        threads: list[Thread]
    ) -> list["ThreadBean"]:
        return [
            cls.from_model(thread)
            for thread in threads
        ]
```

共有Beanおよび画面単位のBeanには、原則としてデータ変換メソッドを定義しない。

### 4.2.7 コンテキストへの受け渡し

画面単位のBeanを直接Djangoのコンテキストに設定する。

コンテキストのキー名は全画面共通で `bean` とする。

Beanの属性を個別に展開せず、画面単位のBeanとして受け渡すことで、コンテキスト内の変数名の重複を抑制し、画面表示用データであることを明確にする。

| 項目 | 設計方針 |
| --- | --- |
| コンテキストキー | bean |
| Beanの受け渡し | 画面単位のBeanを直接渡す |
| Beanの属性展開 | 行わない |
| 辞書への変換 | 行わない |
| 共有ヘッダー | `bean.header` |
| エラーダイヤログ | `bean.error_dialog` |
| 一覧情報 | for文で展開して参照する |
| 日時の表示形式 | Template側で設定する |
| HTMLの表示制御 | Template側で行う |

#### Handler側の記述例

```python
return render(
    request,
    "thread.html",
    {"bean": thread_list_bean}
)
```

#### Template側の記述例

```html
<!-- 共有ヘッダー -->
{% if bean.header.is_logged_in %}
    {{ bean.header.user_name }}
{% endif %}

<!-- スレッド一覧 -->
{% for thread in bean.threads %}
    {{ thread.title }}
    {{ thread.updated_dtm }}
{% endfor %}

<!-- エラーダイヤログ -->
{% if bean.error_dialog.is_error %}
    {{ bean.error_dialog.message }}
{% endif %}
```

共有ヘッダーおよびエラーダイヤログについては、全画面で同一の参照方法を使用する。

#### 投稿入力情報の引き継ぎ

スレッド投稿およびレス投稿では、以下の方針で入力情報を取り扱う。

| 操作・状態 | 入力情報の取り扱い |
| --- | --- |
| 投稿画面の初期表示 | 空文字 |
| 入力エラー発生時 | 維持する |
| 投稿確認画面への遷移時 | 維持する |
| 投稿確認画面で「いいえ」を押下した場合 | 維持する |
| 投稿確認画面で「はい」を押下し、登録に失敗した場合 | 維持する |
| 投稿成功時 | クリアする |

入力エラー時は、Handlerが入力情報を設定したBeanを生成し、投稿画面を再表示する。

投稿確認画面からの入力情報の引き継ぎには、HTMLのhidden属性を持つ入力要素およびPOSTを使用する。

セッションやDBへの入力情報の一時保存は行わない。

hiddenによって送信された値は改変される可能性があるため、登録処理時にはHandlerで再検証する。

なお、Beanのインスタンス自体をリクエスト間で保持することは行わず、Handlerがリクエストごとに必要なBeanを生成する。

### 4.2.8 例外処理

Beansでは独自の例外処理および独自例外クラスの定義を行わない。

インスタンス生成時やデータ変換時に発生した例外はHandlerへ伝播させる。

以下の処理はHandlerが担当する。

- 発生した例外の捕捉
- エラー内容の判定
- エラーメッセージの決定
- ログ出力
- ErrorDialogBeanへのエラー情報の設定
- エラー発生時の画面制御

Beansは例外オブジェクトやスタックトレースを保持せず、画面表示に必要なエラー情報のみを保持する。

### 4.2.9 依存関係

Beansの依存関係は以下のとおりとする。

```mermaid
flowchart TD
    H[Handler] --> S[Service]
    H --> A[画面単位のBean]
    H --> B[共有Bean]
    H --> C[データ単位のBean]

    S --> M[Model]

    A --> B
    A --> C
    C -->|属性抽出| M

    H -->|コンテキストに設定| T[Template]
    T -.->|属性参照| A
```

| 依存元 | 依存先 | 可否 |
| --- | --- | --- |
| 画面単位のBean | 共有Bean | 可 |
| 画面単位のBean | データ単位のBean | 可 |
| データ単位のBean | Model | 可（属性抽出のみ） |
| 画面単位のBean | Model | 不可 |
| 共有Bean | Model | 不可 |
| Beans | Service | 不可 |
| Beans | Handler | 不可 |
| Beans | セッション | 不可 |
| Beans | HttpRequest | 不可 |
| Beans | HttpResponse | 不可 |

Beansは画面表示に必要な情報の保持および単純なデータ変換に責務を限定し、業務処理や画面制御に関するクラスへの依存を持たない構成とする。

</details>
### 4.3 Handler共通設計方針

今後の詳細設計時に定義する。

## 5. クラス図について

本構成はVer.2での実装を対象とする。

本書ではアプリケーションの全体構成、ファイル構成および共通設計方針を定義する。

各クラスの属性・メソッド・関連・依存関係などの詳細は、個別設計書およびクラス図にて定義する。

Serviceの個別設計は完了しており、BeansおよびHandlerの詳細設計とService全体のクラス図は今後作成する。

なお、URLおよびViewの詳細については、関数図にて定義する。

設計内容は、詳細設計および実装時に必要に応じて見直すものとする。

### Service全体クラス図

[Service全体クラス図](./Service/Service全体クラス図.md)
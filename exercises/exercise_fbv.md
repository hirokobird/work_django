# Django 演習問題：FBV（関数ベースビュー）でイベント登録アプリを作ろう

これまでに学習した `bookapp` の内容を振り返りながら、**新規プロジェクトの作成からデータベース登録・一覧表示まで**を一通り自分の力で実装してみましょう。

今回の演習では、CRUD（作成・参照・更新・削除）すべてではなく、基本となる **「一覧表示」** と **「新規登録」** の2つの機能に絞って作成します。

---

## 1. 完成イメージ（仕様）

イベントの「イベント名」「主催者」「開催日」をデータベースに保存し、一覧で閲覧できるシンプルなアプリを作成します。

| 項目      | 設定内容                         |
| :------ | :--------------------------- |
| プロジェクト名 | `practice`                   |
| アプリ名    | `eventapp`                   |
| モデル名    | `Event`                      |
| フォーム名   | `EventForm`（`ModelForm` を継承） |
| 画面・機能   | ① イベント一覧表示<br>② イベント新規登録     |

### URL設計

| URL | ビュー関数名 | URL名（`name`） | 役割 |
| :--- | :--- | :--- | :--- |
| `/events/` | `event_list` | `event_list` | 登録済みイベントの一覧を表示する |
| `/events/new/` | `event_create` | `event_create` | 新しいイベントを登録するフォームを表示・保存する |

---

## 2. 作業手順

### Step 1：プロジェクトの作成

1. 任意の作業用フォルダを作成し、ターミナル（コマンドプロンプト）でそのフォルダへ移動する。
2. 新規プロジェクト **`practice`** を作成する。
   - ※この `practice` プロジェクトは、今後の演習を行う際にも引き続き練習用プロジェクトとして使用します。

> **ヒント**：使用するコマンドは `django-admin startproject ...` です。
> ※ 「Device Guard ポリシーによってブロックされました」と出る場合は、以下のコマンドにしてください。
> 　`python -m django startproject ...`

---

### Step 2：アプリの作成

1. 作成した `practice` フォルダへ移動する（`manage.py` がある階層）。
2. 新規アプリ **`eventapp`** を作成する。

> **ヒント**：使用するコマンドは `python manage.py startapp ...` です。

---

### Step 3：プロジェクトの初期設定（`practice/settings.py`）

`practice/settings.py` を開き、以下の設定を行う。

1. `INSTALLED_APPS` に `'eventapp'` を追加する。
2. 言語設定を日本語（`'ja'`）、タイムゾーンを日本時間（`'Asia/Tokyo'`）に変更する。

---

### Step 4：モデルの作成とマイグレーション（`eventapp/models.py`）

`eventapp/models.py` に **`Event`** モデルを定義する。

| フィールド名 | フィールド型 | 制約・内容 |
| :--- | :--- | :--- |
| `name` | `CharField` | 最大50文字（イベント名） |
| `organizer` | `CharField` | 最大20文字（主催者） |
| `event_date` | `DateField` | 開催日 |

- `__str__` メソッドを定義し、イベント名（`self.name`）を返すようにする。
- モデル定義後、`makemigrations` と `migrate` を実行してデータベースにテーブルを作成する。

---

### Step 5：フォームの作成（`eventapp/forms.py`）

`eventapp` フォルダ内に `forms.py` を新規作成し、`Event` モデルに紐づく **`EventForm`**（`forms.ModelForm` を継承）を作成する。

- `Meta` クラスで以下を設定する：
  - `model`: `Event`
  - `fields`: `['name', 'organizer', 'event_date']`
  - `labels`: `name` を `'イベント名'`、`organizer` を `'主催者'`、`event_date` を `'開催日'` に設定
  - `widgets`: `event_date` をカレンダーから日付選択できるようにする（`forms.DateInput(attrs={'type': 'date'})`）

---

### Step 6：ビュー関数（FBV）の作成（`eventapp/views.py`）

`eventapp/views.py` に以下の2つのビュー関数を作成する。

1. **`event_list(request)`**
   - `Event` モデルのデータをすべて取得する（`Event.objects.all()`）。
   - render関数の設定では、テンプレート `eventapp/event_list.html` に取得したデータを渡して表示する（コンテキストのキー名は `'event_list'` とする）。
2. **`event_create(request)`**
   - **POSTリクエストのとき**：
     - 送信されたデータ（`request.POST`）を `EventForm` に渡す。
     - `form.is_valid()` で入力チェックを行い、問題なければ `form.save()` でデータベースに保存する。
     - 保存後、`redirect('event_list')` で一覧画面へリダイレクトする。
   - **GETリクエストのとき**：
     - 空の `EventForm()` を作成する。
   - render関数の設定は、テンプレート `eventapp/event_form.html` にフォームを渡して表示する。

---

### Step 7：URLルーティングの設定

1. **プロジェクト側：`practice/urls.py`**：
   - `include` をインポートし、`'events/'` へのアクセスを `eventapp.urls` に振り分ける。
2. **アプリ側：`eventapp/urls.py`**（新規作成）：
   - `''` → `views.event_list`（`name='event_list'`）
   - `'new/'` → `views.event_create`（`name='event_create'`）

---

### Step 8：テンプレートの作成

`eventapp/templates/eventapp/` フォルダを作成し、以下の2つのHTMLファイルを作成する。

1. **`event_list.html`（イベント一覧画面）**
   - 見出し（例：`イベント一覧`）を表示する。
   - 新規登録画面へのリンク（`{% url 'event_create' %}`）を設置する。
   - `event_list` にデータがある場合は、`{% for %}` で各イベントの **イベント名・主催者・開催日** を箇条書きなどで一覧表示する。
   - データが1件もない場合は「登録されているイベントはありません。」と表示する。
2. **`event_form.html`（イベント新規登録画面）**
   - 見出し（例：`イベント新規登録`）を表示する。
   - `<form method="post">` を用意し、以下を含める：
     - `{% csrf_token %}`
     - フォームの出力（`{{ form.as_p }}` など）
     - 送信ボタン（`<button type="submit">登録</button>`）
   - 一覧画面へ戻るリンク（`{% url 'event_list' %}`）を設置する。

---

## 3. 動作確認チェックリスト

開発サーバーを起動（`python manage.py runserver`）し、ブラウザで以下を確認しましょう。

- [ ] `http://127.0.0.1:8000/events/` にアクセスし、初期状態では「登録されているイベントはありません。」と表示される。
- [ ] 「新規登録」リンクをクリックすると、`http://127.0.0.1:8000/events/new/` に遷移する。
- [ ] 「イベント名」「主催者」「開催日」（カレンダー入力）の入力欄が表示される。
- [ ] イベント名・主催者・開催日を入力して「登録」ボタンを押すと、一覧画面（`/events/`）へリダイレクトされ、登録した内容が表示される。
- [ ] 複数件のイベントを登録し、すべて一覧に表示される。
- [ ] ブラウザを再読み込み（F5）しても、登録したデータが消えずに残っている（DBに保存されている）。

---

## 4. チャレンジ問題（任意）

基本機能が完成したら、以下の機能追加にも挑戦してみましょう。

1. **開催日順に並べ替える**
   - 一覧画面でイベントが開催日の早い順（昇順）に表示されるように、`event_list` ビューのクエリを工夫してみましょう（ヒント：`order_by()`）。
2. **登録完了メッセージを表示する**
   - `django.contrib.messages` を使い、イベントを登録した直後の一覧画面に「イベントを登録しました。」とメッセージが表示されるようにしてみましょう。

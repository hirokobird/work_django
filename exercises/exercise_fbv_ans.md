# Django 演習問題 解答例：FBV（関数ベースビュー）イベント登録アプリ

`exercise_fbv.md` の解答例と解説です。  
実際に動作する練習用プロジェクト一式は、ワークスペース直下の `practice/`（`myproject/` と同じ階層）に格納されています。  
今後 CBV（クラスベースビュー）などの演習を追加する際も、この `practice/` プロジェクト内に新しいアプリを追加して利用できます。

---

## 完成時のディレクトリ構成（主なファイル）

```text
practice/
├── manage.py
├── db.sqlite3
├── practice/
│   ├── settings.py        # アプリ登録・日本語化
│   └── urls.py            # /events/ を eventapp へ振り分け
└── eventapp/
    ├── models.py          # Event モデル定義
    ├── forms.py           # EventForm（ModelForm）定義
    ├── views.py           # FBV（event_list, event_create）
    ├── urls.py            # アプリ内のURL定義
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/
        └── eventapp/
            ├── event_list.html   # 一覧画面
            └── event_form.html   # 新規登録画面
```

---

## Step 1：プロジェクトの作成

任意の作業用フォルダに移動したうえで、以下のコマンドを実行します。

```bash
# 新規プロジェクト「practice」を作成
django-admin startproject practice
```

> **ポイント**：`django-admin` コマンドが認識されない環境では、`python -m django startproject practice` で代用できます。

---

## Step 2：アプリの作成

作成した `practice` フォルダへ移動し、新規アプリ `eventapp` を作成します。

```bash
# プロジェクトのフォルダへ移動
cd practice

# 新規アプリ「eventapp」を作成
python manage.py startapp eventapp
```

---

## Step 3：プロジェクトの初期設定（`practice/settings.py`）

該当箇所を以下のように変更・追記します。

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'eventapp',  # ← 追加
]
```

```python
LANGUAGE_CODE = 'ja'

TIME_ZONE = 'Asia/Tokyo'
```

> **ポイント**：`INSTALLED_APPS` に `'eventapp'` を追加し忘れると、マイグレーションの対象にならず、テンプレートも自動検出されません。

---

## Step 4：モデルの作成とマイグレーション

### `eventapp/models.py`

```python
from django.db import models


# Eventモデルを定義
class Event(models.Model):
    # イベント名（最大50文字）
    name = models.CharField(max_length=50)

    # 主催者（最大20文字）
    organizer = models.CharField(max_length=20)

    # 開催日
    event_date = models.DateField()

    # オブジェクトの文字列表現を定義
    def __str__(self):
        return self.name
```

### マイグレーションの実行

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Step 5：フォームの作成（`eventapp/forms.py`）

`eventapp/` フォルダ内に `forms.py` を新規作成します。

```python
from django import forms
from .models import Event


# Eventモデルに基づいたフォームを定義
class EventForm(forms.ModelForm):
    class Meta:
        # フォームに基づくモデルを指定
        model = Event
        # フォームに表示するフィールドを指定
        fields = ['name', 'organizer', 'event_date']
        # 画面に表示するラベル名を日本語に変更
        labels = {
            'name': 'イベント名',
            'organizer': '主催者',
            'event_date': '開催日',
        }
        # 開催日をカレンダーから選択できるようにする
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
        }
```

> **ポイント**：`widgets` に `forms.DateInput(attrs={'type': 'date'})` を指定すると、HTML上で `<input type="date">` が出力され、ブラウザ標準のカレンダー入力が使えます。

---

## Step 6：ビュー関数（FBV）の作成（`eventapp/views.py`）

```python
from django.shortcuts import render, redirect
from .models import Event
from .forms import EventForm


# ============================================================
# イベントの一覧表示
# ============================================================
def event_list(request):
    # すべてのイベントをデータベースから取得
    events = Event.objects.all()
    # 'event_list.html' テンプレートにイベントデータを渡して表示
    return render(request, 'eventapp/event_list.html', {'event_list': events})


# ============================================================
# イベントの新規登録
# ============================================================
def event_create(request):
    if request.method == 'POST':
        # フォームにPOSTデータをバインド
        form = EventForm(request.POST)
        if form.is_valid():
            # フォームのデータが有効ならデータベースに保存
            form.save()
            # 一覧画面にリダイレクト
            return redirect('event_list')
    else:
        # GETリクエストの場合は空のフォームを表示
        form = EventForm()
    # 'event_form.html' テンプレートにフォームデータを渡して表示
    return render(request, 'eventapp/event_form.html', {'form': form})
```

> **ポイント**：登録成功後に `render` ではなく `redirect('event_list')` を使うことで、ブラウザの再読み込みによる二重登録を防ぎます（PRGパターン）。

---

## Step 7：URLルーティングの設定

### `practice/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 'events/'のURLがリクエストされたとき、eventappのURLパターンに委任する
    path('events/', include('eventapp.urls')),
]
```

### `eventapp/urls.py`（新規作成）

```python
from django.urls import path
from . import views

# URLパターンのリストを定義
urlpatterns = [
    # イベントの一覧表示ビューに対応するURLパターン
    # 例: /events/
    path('', views.event_list, name='event_list'),

    # イベントの新規登録ビューに対応するURLパターン
    # 例: /events/new/
    path('new/', views.event_create, name='event_create'),
]
```

---

## Step 8：テンプレートの作成

`eventapp/templates/eventapp/` のように、**`templates` の中にアプリ名と同じフォルダを作る**のが Django の推奨構成です（他のアプリとテンプレート名が衝突するのを防ぐため）。

### `eventapp/templates/eventapp/event_list.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>イベント一覧</title>
</head>
<body>
    <h1>イベント一覧</h1>
    <p><a href="{% url 'event_create' %}">新規登録</a></p>

    {% if event_list %}
        <ul>
            {% for event in event_list %}
                <li>{{ event.name }}（主催者：{{ event.organizer }}／開催日：{{ event.event_date }}）</li>
            {% endfor %}
        </ul>
    {% else %}
        <p>登録されているイベントはありません。</p>
    {% endif %}
</body>
</html>
```

### `eventapp/templates/eventapp/event_form.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>イベント新規登録</title>
</head>
<body>
    <h1>イベント新規登録</h1>

    <form method="post">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">登録</button>
    </form>

    <p><a href="{% url 'event_list' %}">一覧へ戻る</a></p>
</body>
</html>
```

> **ポイント**：
> - `method="post"` のフォームには必ず `{% csrf_token %}` を記述します。記述がないと送信時に `403 Forbidden (CSRF verification failed)` エラーになります。
> - `bookapp` のように項目ごとのレイアウトやエラー表示を細かく制御したい場合は、`{{ form.as_p }}` の代わりに `{% for field in form %}` を使って展開することもできます。

---

## 動作確認

`practice` フォルダ（`manage.py` がある階層）で開発サーバーを起動します。

```bash
python manage.py runserver
```

ブラウザで `http://127.0.0.1:8000/events/` にアクセスし、一覧表示と新規登録の動作を確認します。

---

## チャレンジ問題（発展課題）の解答例

### 1. 開催日順に並べ替える

`eventapp/views.py` の `event_list` を以下のように変更します。

```python
def event_list(request):
    # 開催日の早い順（昇順）に並べて取得
    events = Event.objects.all().order_by('event_date')
    return render(request, 'eventapp/event_list.html', {'event_list': events})
```

※新しい日付順（降順）にしたい場合は `order_by('-event_date')` とします。

### 2. 登録完了メッセージを表示する

`eventapp/views.py` で `messages` をインポートし、保存後にメッセージを追加します。

```python
from django.contrib import messages
```

```python
        if form.is_valid():
            form.save()
            messages.success(request, 'イベントを登録しました。')
            return redirect('event_list')
```

`eventapp/templates/eventapp/event_list.html` にメッセージ表示部分を追加します。
	<!-- <h1>イベント一覧</h1> の下部に以下を追記-->
```html
    {% if messages %}
        <ul>
            {% for message in messages %}
                <li>{{ message }}</li>
            {% endfor %}
        </ul>
    {% endif %}
```
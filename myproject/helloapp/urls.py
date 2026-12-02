# URLパターンを定義するためのpath関数をインポート
from django.urls import path
# 現在のディレクトリのviewsモジュールをインポート
from . import views

urlpatterns = [
    # 'hello/'のURLがリクエストされたとき、
    # viewsモジュールのshow_hello関数を呼び出す
    path('hello/', views.show_hello, name='hello'),
    # 'practice/'のURLがリクエストされたとき、
    # viewsモジュールのshow_practice関数を呼び出す（この1行を追記）
    path('practice/', views.show_practice, name='practice'),
]
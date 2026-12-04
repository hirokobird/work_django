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

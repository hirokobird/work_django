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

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

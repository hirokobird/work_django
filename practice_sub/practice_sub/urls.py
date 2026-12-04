from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 'events/'のURLがリクエストされたとき、eventappのURLパターンに委任する
    path('events/', include('eventapp.urls')),
]
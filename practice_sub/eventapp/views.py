from django.shortcuts import render, redirect
from .models import Event
from .forms import EventForm
from django.contrib import messages


# ============================================================
# イベントの一覧表示
# ============================================================
def event_list(request):
    # すべてのイベントをデータベースから取得
    events = Event.objects.all().order_by('event_date')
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
            messages.success(request, 'イベントを登録しました。')
            # 一覧画面にリダイレクト
            return redirect('event_list')
    else:
        # GETリクエストの場合は空のフォームを表示
        form = EventForm()
    # 'event_form.html' テンプレートにフォームデータを渡して表示
    return render(request, 'eventapp/event_form.html', {'form': form})
from django.shortcuts import render
from django.http import HttpResponse

# ------------------------------------------------------
# ビュー関数を定義
# "ハロー、Django！"というテキストを含むHTTPレスポンスを返す
# ------------------------------------------------------
def show_hello(request):
    return HttpResponse("ハロー、Django！")

# ------------------------------------------------------
# 練習ページのビュー関数を追記
# "これは練習ページです"というテキストを含むHTTPレスポンスを返す
# ------------------------------------------------------
def show_practice(request):
    return HttpResponse("これは練習ページです")

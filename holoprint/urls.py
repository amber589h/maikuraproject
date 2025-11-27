from django.urls import path
from . import views

# URLパターンを逆引きできるように名前を付ける
app_name = 'holoprint'

# URLパターンを登録する変数
urlpatterns = [
    # photoアプリへのアクセスはviewsモジュールのIndexViewを実行
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreateHoloPrintView.as_view(), name='post'),
    # 投稿ができたら
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),
    path('holoprint-detail/<int:pk>', views.DetailView.as_view(), name='holoprint_detail'),
    path('contact/', views.ContactView.as_view(), name='contact'),


]
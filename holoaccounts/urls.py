from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

# URLパターンを逆引きできるように名前を付ける
app_name = 'holoaccounts'

# URLパターンを登録する変数
urlpatterns = [
    # photoアプリへのアクセスはviewsモジュールのIndexViewを実行
    path('signup/', views.SignUpView.as_view(), name='sigup'),
    path('signup_success/',views.SignUpSuccessView.as_view(),name='signup_success'),
    # ログイン用のテンプレート(フォーム)をレンダリング
    path('login/',
         # ログイン用のテンプレート(フォーム)をレンダリング
         auth_views.LoginView.as_view(template_name='login.html'),
         name='login'
         ),
    path('logout/',auth_views.LogoutView.as_view(template_name='logout.html'),name='logout'),
]
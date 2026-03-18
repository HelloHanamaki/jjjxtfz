from django.urls import path
from .views import UserRegisterView, UserLoginView, UserInfoView, TokenRefreshView, UserUpdateView

urlpatterns = [
    # 用户注册
    path('register/', UserRegisterView.as_view(), name='user-register'),
    # 用户登录
    path('login/', UserLoginView.as_view(), name='user-login'),
    # 获取用户信息
    path('info/', UserInfoView.as_view(), name='user-info'),
    # 刷新token
    path('refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    # 更新用户设置
    path('update/', UserUpdateView.as_view(), name='user-update'),
]
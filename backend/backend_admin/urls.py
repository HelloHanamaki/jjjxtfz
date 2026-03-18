from django.urls import path
from .views import (
    # 后台管理员管理
    AdminUserListCreateView, AdminUserRetrieveUpdateDestroyView,
    # 集采集销管理
    CollectivePurchaseListCreateView, CollectivePurchaseRetrieveUpdateDestroyView,
    # 撮合交易管理
    TradingMatchListCreateView, TradingMatchRetrieveUpdateDestroyView,
    # 共享制造管理
    ManufacturingShareListCreateView, ManufacturingShareRetrieveUpdateDestroyView,
    # 物流仓储管理
    LogisticsServiceListCreateView, LogisticsServiceRetrieveUpdateDestroyView,
    # 金融服务管理
    FinancialProductListCreateView, FinancialProductRetrieveUpdateDestroyView,
    # 用户管理
    UserListCreateView, UserRetrieveUpdateDestroyView, UserPasswordResetView
)

urlpatterns = [
    # 后台管理员管理
    path('admins/', AdminUserListCreateView.as_view(), name='admin-list-create'),
    path('admins/<int:pk>/', AdminUserRetrieveUpdateDestroyView.as_view(), name='admin-detail'),
    
    # 集采集销管理
    path('collective/', CollectivePurchaseListCreateView.as_view(), name='collective-list-create'),
    path('collective/<int:pk>/', CollectivePurchaseRetrieveUpdateDestroyView.as_view(), name='collective-detail'),
    
    # 撮合交易管理
    path('trading/', TradingMatchListCreateView.as_view(), name='trading-list-create'),
    path('trading/<int:pk>/', TradingMatchRetrieveUpdateDestroyView.as_view(), name='trading-detail'),
    
    # 共享制造管理
    path('manufacturing/', ManufacturingShareListCreateView.as_view(), name='manufacturing-list-create'),
    path('manufacturing/<int:pk>/', ManufacturingShareRetrieveUpdateDestroyView.as_view(), name='manufacturing-detail'),
    
    # 物流仓储管理
    path('logistics/', LogisticsServiceListCreateView.as_view(), name='logistics-list-create'),
    path('logistics/<int:pk>/', LogisticsServiceRetrieveUpdateDestroyView.as_view(), name='logistics-detail'),
    
    # 金融服务管理
    path('finance/', FinancialProductListCreateView.as_view(), name='finance-list-create'),
    path('finance/<int:pk>/', FinancialProductRetrieveUpdateDestroyView.as_view(), name='finance-detail'),
    
    # 用户管理
    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserRetrieveUpdateDestroyView.as_view(), name='user-detail'),
    path('users/<int:pk>/reset-password/', UserPasswordResetView.as_view(), name='user-reset-password'),
]

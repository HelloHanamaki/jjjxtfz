"""
URL configuration for industry_platform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 认证相关路由
    path('api/auth/', include('auth_app.urls')),
    # 集采集销模块路由
    path('api/collective-purchasing/', include('collective_purchasing.urls')),
    # 撮合交易模块路由
    path('api/trading/', include('trading.urls')),
    # 物流仓储模块路由
    path('api/logistics/', include('logistics.urls')),
    # 共享制造模块路由
    path('api/shared-manufacturing/', include('shared_manufacturing.urls')),
    # 金融服务模块路由
    path('api/finance/', include('finance.urls')),
    # 后台管理模块路由
    path('api/backend-admin/', include('backend_admin.urls')),
]

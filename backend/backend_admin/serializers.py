from rest_framework import serializers
from .models import (
    AdminUser, CollectivePurchase, TradingMatch, 
    ManufacturingShare, LogisticsService, FinancialProduct
)
from auth_app.models import CustomUser

# 后台管理员序列化器
class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdminUser
        fields = ['id', 'user', 'name', 'phone', 'created_at', 'updated_at']

# 集采集销序列化器
class CollectivePurchaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectivePurchase
        fields = ['id', 'title', 'description', 'type', 'status', 'created_at', 'updated_at']

# 撮合交易序列化器
class TradingMatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = TradingMatch
        fields = ['id', 'title', 'description', 'type', 'status', 'created_at', 'updated_at']

# 共享制造序列化器
class ManufacturingShareSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManufacturingShare
        fields = ['id', 'title', 'description', 'type', 'status', 'created_at', 'updated_at']

# 物流仓储序列化器
class LogisticsServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = LogisticsService
        fields = ['id', 'title', 'description', 'type', 'status', 'created_at', 'updated_at']

# 金融服务序列化器
class FinancialProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialProduct
        fields = [
            'id', 'title', 'description', 'type', 'status', 
            'amount', 'rate', 'term', 'coverage', 'premium', 
            'equity', 'provider', 'conditions', 'required_materials',
            'created_at', 'updated_at'
        ]

# 用户管理序列化器
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id', 'phone', 'username', 'contact_name', 
            'company_name', 'company_location', 'unified_social_credit_code',
            'is_active', 'registration_time'
        ]

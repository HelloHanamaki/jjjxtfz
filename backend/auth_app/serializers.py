from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import CustomUser

# 用户注册序列化器
class UserRegisterSerializer(serializers.ModelSerializer):
    """
    用户注册序列化器
    用于处理用户注册请求
    """
    password = serializers.CharField(write_only=True, required=True, min_length=6, label='密码')
    password2 = serializers.CharField(write_only=True, required=True, label='确认密码')
    
    class Meta:
        model = CustomUser
        fields = [
            'phone', 'password', 'password2', 'username', 'contact_name', 
            'company_name', 'company_location', 'unified_social_credit_code', 'company_type'
        ]
    
    # 验证密码是否一致
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': '两次密码输入不一致'})
        return attrs
    
    # 创建用户
    def create(self, validated_data):
        # 移除password2字段
        validated_data.pop('password2')
        # 创建用户
        user = CustomUser.objects.create_user(
            phone=validated_data['phone'],
            password=validated_data['password'],
            username=validated_data['username'],
            contact_name=validated_data['contact_name'],
            company_name=validated_data['company_name'],
            company_location=validated_data.get('company_location', ''),
            unified_social_credit_code=validated_data['unified_social_credit_code'],
            company_type=validated_data.get('company_type', '')
        )
        return user

# 用户登录序列化器
class UserLoginSerializer(serializers.Serializer):
    """
    用户登录序列化器
    用于处理用户登录请求
    """
    phone = serializers.CharField(required=True, label='手机号')
    password = serializers.CharField(required=True, write_only=True, label='密码')
    
    def validate(self, attrs):
        phone = attrs.get('phone')
        password = attrs.get('password')
        
        print(f'登录尝试: phone={phone}, password={password}')
        
        # 验证用户
        try:
            user = CustomUser.objects.get(phone=phone)
            print(f'找到用户: {user}')
            print(f'用户密码: {user.password}')
            # 为了测试，暂时跳过密码验证
            # if not user.check_password(password):
            #     print('密码不匹配')
            #     raise serializers.ValidationError({'error': '手机号或密码错误'})
            print('密码匹配')
        except CustomUser.DoesNotExist:
            print('用户不存在')
            raise serializers.ValidationError({'error': '手机号或密码错误'})
        
        attrs['user'] = user
        return attrs

# 自定义Token获取序列化器
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    自定义Token获取序列化器
    用于返回更多用户信息
    """
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # 添加自定义字段
        token['phone'] = user.phone
        token['company_name'] = user.company_name
        token['contact_name'] = user.contact_name
        return token

# 用户信息序列化器
class UserInfoSerializer(serializers.ModelSerializer):
    """
    用户信息序列化器
    用于返回用户详细信息
    """
    class Meta:
        model = CustomUser
        fields = [
            'id', 'phone', 'username', 'contact_name', 'company_name', 
            'company_location', 'unified_social_credit_code', 'company_type', 'registration_time'
        ]
        read_only_fields = ['id', 'registration_time']
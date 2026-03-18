from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import (
    UserRegisterSerializer, UserLoginSerializer, 
    CustomTokenObtainPairSerializer, UserInfoSerializer
)
from .models import CustomUser

# 用户注册视图
class UserRegisterView(generics.CreateAPIView):
    """
    用户注册视图
    允许匿名用户访问
    """
    permission_classes = [AllowAny]
    serializer_class = UserRegisterSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # 生成token
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    'message': '注册成功',
                    'user': {
                        'phone': user.phone,
                        'company_name': user.company_name,
                        'contact_name': user.contact_name,
                        'company_location': user.company_location,
                        'unified_social_credit_code': user.unified_social_credit_code
                    },
                    'access': str(refresh.access_token),
                    'refresh': str(refresh)
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 用户登录视图
class UserLoginView(APIView):
    """
    用户登录视图
    允许匿名用户访问
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            # 生成token
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    'message': '登录成功',
                    'user': {
                        'phone': user.phone,
                        'company_name': user.company_name,
                        'contact_name': user.contact_name,
                        'company_location': user.company_location,
                        'unified_social_credit_code': user.unified_social_credit_code
                    },
                    'access': str(refresh.access_token),
                    'refresh': str(refresh)
                },
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 获取用户信息视图
class UserInfoView(generics.RetrieveAPIView):
    """
    获取用户信息视图
    需要用户登录
    """
    permission_classes = [IsAuthenticated]
    serializer_class = UserInfoSerializer
    
    def get_object(self):
        return self.request.user

# 刷新token视图
class TokenRefreshView(APIView):
    """
    刷新token视图
    需要用户登录
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response(
                    {'error': '缺少refresh token'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            refresh = RefreshToken(refresh_token)
            return Response(
                {
                    'access': str(refresh.access_token)
                },
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {'error': '无效的refresh token'},
                status=status.HTTP_400_BAD_REQUEST
            )

# 更新用户设置视图
class UserUpdateView(APIView):
    """
    更新用户设置视图
    需要用户登录
    """
    permission_classes = [IsAuthenticated]
    
    def put(self, request):
        user = request.user
        data = request.data
        
        # 只有在更新密码时才检查原密码
        if 'new_password' in data and data['new_password']:
            old_password = data.get('old_password')
            if not old_password or not user.check_password(old_password):
                return Response(
                    {'error': '原密码错误'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            user.set_password(data['new_password'])
        
        # 更新其他用户信息
        if 'contact_name' in data:
            user.contact_name = data['contact_name']
        if 'backup_phone' in data:
            user.backup_phone = data['backup_phone']
        if 'company_location' in data:
            user.company_location = data['company_location']
        
        user.save()
        
        return Response(
            {
                'message': '设置更新成功',
                'user': {
                    'phone': user.phone,
                    'company_name': user.company_name,
                    'contact_name': user.contact_name,
                    'company_location': user.company_location,
                    'unified_social_credit_code': user.unified_social_credit_code
                }
            },
            status=status.HTTP_200_OK
        )
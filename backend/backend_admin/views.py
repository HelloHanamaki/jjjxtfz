from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from .models import (
    AdminUser, CollectivePurchase, TradingMatch, 
    ManufacturingShare, LogisticsService, FinancialProduct
)
from .serializers import (
    AdminUserSerializer, CollectivePurchaseSerializer, 
    TradingMatchSerializer, ManufacturingShareSerializer, 
    LogisticsServiceSerializer, FinancialProductSerializer,
    UserSerializer
)
from auth_app.models import CustomUser

# 后台管理员管理
class AdminUserListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = AdminUser.objects.all()
    serializer_class = AdminUserSerializer

class AdminUserRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = AdminUser.objects.all()
    serializer_class = AdminUserSerializer

# 集采集销管理
class CollectivePurchaseListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = CollectivePurchase.objects.all()
    serializer_class = CollectivePurchaseSerializer

class CollectivePurchaseRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = CollectivePurchase.objects.all()
    serializer_class = CollectivePurchaseSerializer

# 撮合交易管理
class TradingMatchListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = TradingMatch.objects.all()
    serializer_class = TradingMatchSerializer

class TradingMatchRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = TradingMatch.objects.all()
    serializer_class = TradingMatchSerializer

# 共享制造管理
class ManufacturingShareListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = ManufacturingShare.objects.all()
    serializer_class = ManufacturingShareSerializer

class ManufacturingShareRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = ManufacturingShare.objects.all()
    serializer_class = ManufacturingShareSerializer

# 物流仓储管理
class LogisticsServiceListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = LogisticsService.objects.all()
    serializer_class = LogisticsServiceSerializer

class LogisticsServiceRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = LogisticsService.objects.all()
    serializer_class = LogisticsServiceSerializer

# 金融服务管理
class FinancialProductListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = FinancialProduct.objects.all()
    serializer_class = FinancialProductSerializer

class FinancialProductRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = FinancialProduct.objects.all()
    serializer_class = FinancialProductSerializer

# 用户管理
class UserListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

class UserRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

# 用户密码重置
class UserPasswordResetView(generics.UpdateAPIView):
    permission_classes = [IsAdminUser]
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    
    def update(self, request, *args, **kwargs):
        user = self.get_object()
        new_password = request.data.get('new_password')
        if new_password:
            user.set_password(new_password)
            user.save()
            return Response({'message': '密码重置成功'}, status=status.HTTP_200_OK)
        return Response({'error': '请提供新密码'}, status=status.HTTP_400_BAD_REQUEST)

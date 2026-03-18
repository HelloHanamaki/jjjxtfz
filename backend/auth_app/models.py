from django.db import models
from django.contrib.auth.models import AbstractUser

# 自定义用户模型
class CustomUser(AbstractUser):
    """
    自定义用户模型，继承自AbstractUser
    添加了企业相关的字段
    """
    # 手机号（用于登录）
    phone = models.CharField(max_length=11, unique=True, verbose_name='手机号')
    # 联系人姓名
    contact_name = models.CharField(max_length=50, verbose_name='联系人姓名')
    # 公司名称
    company_name = models.CharField(max_length=200, verbose_name='公司名称')
    # 公司地点
    company_location = models.CharField(max_length=200, verbose_name='公司地点')
    # 社会统一信用代码
    unified_social_credit_code = models.CharField(max_length=18, unique=True, verbose_name='社会统一信用代码')
    # 企业类型（可选）
    company_type = models.CharField(max_length=50, blank=True, verbose_name='企业类型')
    # 注册时间
    registration_time = models.DateTimeField(auto_now_add=True, verbose_name='注册时间')
    
    # 重写USERNAME_FIELD，使用手机号作为登录标识
    USERNAME_FIELD = 'phone'
    # 必需字段（除了USERNAME_FIELD和password）
    REQUIRED_FIELDS = ['username', 'contact_name', 'company_name', 'unified_social_credit_code']
    
    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户管理'
    
    def __str__(self):
        return f'{self.company_name} - {self.contact_name}'
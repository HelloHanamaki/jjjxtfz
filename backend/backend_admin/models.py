from django.db import models
from django.conf import settings

# 后台管理员模型
class AdminUser(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, verbose_name='管理员姓名')
    phone = models.CharField(max_length=11, verbose_name='联系电话')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '后台管理员'
        verbose_name_plural = '后台管理员'

# 集采集销模型
class CollectivePurchase(models.Model):
    title = models.CharField(max_length=200, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    type = models.CharField(max_length=50, verbose_name='类型', choices=[('purchase', '采购'), ('sales', '销售')])
    status = models.CharField(max_length=50, verbose_name='状态', choices=[('active', '活跃'), ('inactive', '不活跃')])
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '集采集销'
        verbose_name_plural = '集采集销'

# 撮合交易模型
class TradingMatch(models.Model):
    title = models.CharField(max_length=200, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    type = models.CharField(max_length=50, verbose_name='类型', choices=[('demand', '需求'), ('supply', '供应')])
    status = models.CharField(max_length=50, verbose_name='状态', choices=[('active', '活跃'), ('inactive', '不活跃')])
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '撮合交易'
        verbose_name_plural = '撮合交易'

# 共享制造模型
class ManufacturingShare(models.Model):
    title = models.CharField(max_length=200, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    type = models.CharField(max_length=50, verbose_name='类型', choices=[('equipment', '设备'), ('capacity', '产能'), ('technology', '技术')])
    status = models.CharField(max_length=50, verbose_name='状态', choices=[('active', '活跃'), ('inactive', '不活跃')])
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '共享制造'
        verbose_name_plural = '共享制造'

# 物流仓储模型
class LogisticsService(models.Model):
    title = models.CharField(max_length=200, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    type = models.CharField(max_length=50, verbose_name='类型', choices=[('logistics', '物流'), ('storage', '仓储')])
    status = models.CharField(max_length=50, verbose_name='状态', choices=[('active', '活跃'), ('inactive', '不活跃')])
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '物流仓储'
        verbose_name_plural = '物流仓储'

# 金融服务模型
class FinancialProduct(models.Model):
    title = models.CharField(max_length=200, verbose_name='标题')
    description = models.TextField(verbose_name='描述')
    type = models.CharField(max_length=50, verbose_name='类型', choices=[('loan', '贷款'), ('insurance', '保险'), ('financing', '融资')])
    status = models.CharField(max_length=50, verbose_name='状态', choices=[('active', '活跃'), ('inactive', '不活跃')])
    amount = models.CharField(max_length=100, verbose_name='额度/金额', blank=True, null=True)
    rate = models.CharField(max_length=50, verbose_name='利率', blank=True, null=True)
    term = models.CharField(max_length=100, verbose_name='期限', blank=True, null=True)
    coverage = models.CharField(max_length=100, verbose_name='保额', blank=True, null=True)
    premium = models.CharField(max_length=100, verbose_name='保费', blank=True, null=True)
    equity = models.CharField(max_length=50, verbose_name='股权比例', blank=True, null=True)
    provider = models.CharField(max_length=200, verbose_name='提供商', blank=True, null=True)
    conditions = models.TextField(verbose_name='申请条件', blank=True, null=True)
    required_materials = models.TextField(verbose_name='所需材料', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '金融服务'
        verbose_name_plural = '金融服务'

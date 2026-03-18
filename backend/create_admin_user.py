from auth_app.models import CustomUser
from backend_admin.models import AdminUser

# 创建管理员用户
user, created = CustomUser.objects.get_or_create(
    phone='13800138000',
    defaults={
        'username': 'admin',
        'password': 'admin123',
        'company_name': '管理员公司',
        'contact_name': '管理员',
        'unified_social_credit_code': '91110000MA12345678',
        'is_staff': True,  # 关键：设置为管理员
        'is_superuser': True  # 设置为超级用户
    }
)

if created:
    user.set_password('admin123')
    user.save()
    print('用户创建成功')
else:
    # 如果用户已存在，确保is_staff和is_superuser为True
    if not user.is_staff or not user.is_superuser:
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print('用户权限已更新')
    else:
        print('用户已存在且权限正确')

# 创建管理员关联
admin_user, created = AdminUser.objects.get_or_create(
    user=user,
    defaults={
        'name': '管理员',
        'phone': '13800138000'
    }
)

if created:
    print('管理员创建成功')
else:
    print('管理员已存在')

print('管理员信息:', admin_user)
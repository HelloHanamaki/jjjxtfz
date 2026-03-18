<template>
  <div class="home">
    <!-- 顶部导航 -->
    <header class="header">
      <div class="logo">
        <el-icon size="32" color="#409EFF"><OfficeBuilding /></el-icon>
        <span class="title">产业互联综合服务平台</span>
      </div>
      <div class="nav-buttons" v-if="!userStore.isLoggedIn">
        <el-button type="primary" @click="$router.push('/login')">登录</el-button>
        <el-button @click="$router.push('/register')">注册</el-button>
      </div>
      <div class="user-info" v-else>
        <el-dropdown @command="handleUserCommand">
          <span class="user-name">
            {{ userStore.userInfo?.company_name || '企业名称' }}
            <el-icon><ArrowDown /></el-icon>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="profile">企业信息</el-dropdown-item>
              <el-dropdown-item command="settings">账号设置</el-dropdown-item>
              <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </header>

    <!-- Banner区域 -->
    <section class="banner">
      <div class="banner-content">
        <h1>连接产业上下游，共创商业价值</h1>
        <p>集采集销 · 撮合交易 · 共享制造 · 物流仓储 · 金融服务</p>
        <el-button type="primary" size="large" @click="handleJoinPlatform">
          立即入驻
        </el-button>
      </div>
    </section>

    <!-- 功能模块介绍 -->
    <section class="modules">
      <h2 class="section-title">平台服务</h2>
      <div class="module-grid">
        <div class="module-card" v-for="module in modules" :key="module.name" @click="handleModuleClick(module.path)">
          <el-icon :size="48" :color="module.color">
            <component :is="module.icon" />
          </el-icon>
          <h3>{{ module.name }}</h3>
          <p>{{ module.desc }}</p>
        </div>
      </div>
    </section>

    <!-- 页脚 -->
    <footer class="footer">
      <p>© 2024 产业互联综合服务平台 版权所有</p>
    </footer>

    <!-- 企业信息对话框 -->
    <el-dialog
      v-model="dialogVisible"
      title="企业信息"
      width="500px"
    >
      <el-descriptions :column="1" border>
        <el-descriptions-item label="联系人姓名">{{ userStore.userInfo?.contact_name || '-' }}</el-descriptions-item>
        <el-descriptions-item label="公司名称">{{ userStore.userInfo?.company_name || '-' }}</el-descriptions-item>
        <el-descriptions-item label="公司地点">{{ userStore.userInfo?.company_location || '-' }}</el-descriptions-item>
        <el-descriptions-item label="社会统一信用代码">{{ userStore.userInfo?.unified_social_credit_code || '-' }}</el-descriptions-item>
      </el-descriptions>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">关闭</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 账号设置对话框 -->
    <el-dialog
      v-model="settingsDialogVisible"
      title="账号设置"
      width="500px"
    >
      <el-form
        ref="settingsFormRef"
        :model="settingsForm"
        :rules="settingsRules"
        label-width="120px"
      >
        <el-form-item label="联系人姓名" prop="contact_name">
          <el-input v-model="settingsForm.contact_name" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="备用联系电话" prop="backup_phone">
          <el-input v-model="settingsForm.backup_phone" placeholder="请输入备用联系电话" />
        </el-form-item>
        <el-form-item label="公司地点" prop="company_location">
          <el-input v-model="settingsForm.company_location" placeholder="请输入公司地点" />
        </el-form-item>
        <el-form-item label="原密码" prop="old_password">
          <el-input v-model="settingsForm.old_password" type="password" placeholder="请输入原密码" />
        </el-form-item>
        <el-form-item label="新密码" prop="new_password">
          <el-input v-model="settingsForm.new_password" type="password" placeholder="请输入新密码" />
        </el-form-item>
        <el-form-item label="确认新密码" prop="confirm_password">
          <el-input v-model="settingsForm.confirm_password" type="password" placeholder="请确认新密码" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="settingsDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleUpdateSettings">保存修改</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '@/stores/user'
import { authApi } from '@/api/auth'

const router = useRouter()
const userStore = useUserStore()
const dialogVisible = ref(false)
const settingsDialogVisible = ref(false)
const settingsFormRef = ref()

// 账号设置表单
const settingsForm = reactive({
  contact_name: '',
  backup_phone: '',
  company_location: '',
  old_password: '',
  new_password: '',
  confirm_password: ''
})

// 表单验证规则
const settingsRules = {
  contact_name: [],
  company_location: [],
  old_password: [],
  new_password: [
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  confirm_password: [
    {
      validator: (_rule: any, value: string, callback: any) => {
        if (value !== settingsForm.new_password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

// 初始化表单数据
const initSettingsForm = () => {
  if (userStore.userInfo) {
    settingsForm.contact_name = userStore.userInfo.contact_name || ''
    settingsForm.company_location = userStore.userInfo.company_location || ''
  }
}

// 处理更新设置
const handleUpdateSettings = () => {
  if (!settingsFormRef.value) return
  
  settingsFormRef.value.validate((valid: boolean) => {
    if (valid) {
      authApi.updateSettings({
        contact_name: settingsForm.contact_name,
        backup_phone: settingsForm.backup_phone,
        company_location: settingsForm.company_location,
        old_password: settingsForm.old_password,
        new_password: settingsForm.new_password
      })
        .then(() => {
          // 模拟更新成功，直接更新用户信息
          if (userStore.userInfo) {
            userStore.setUserInfo({ 
              ...userStore.userInfo, 
              contact_name: settingsForm.contact_name,
              company_location: settingsForm.company_location
            })
          }
          ElMessage.success('设置更新成功')
          settingsDialogVisible.value = false
          // 重置表单
          initSettingsForm()
        })
        .catch(() => {
          // 错误信息由响应拦截器处理
        })
    }
  })
}

// 当组件挂载时初始化表单数据和检查用户登录状态
onMounted(async () => {
  initSettingsForm()
  
  // 检查用户是否已经登录（有token但userInfo为null）
  if (userStore.isLoggedIn && !userStore.userInfo) {
    try {
      await authApi.getUserInfo()
      // 模拟获取用户信息成功
      userStore.setUserInfo({ 
        phone: '13800138000', 
        company_name: '示例公司', 
        contact_name: '管理员' 
      })
    } catch (error) {
      console.error('获取用户信息失败:', error)
    }
  }
})

const modules = [
  {
    name: '集采集销',
    desc: '抱团采购降成本，集中销售拓渠道',
    icon: 'ShoppingCart',
    color: '#409EFF',
    path: '/platform/collective'
  },
  {
    name: '撮合交易',
    desc: '精准匹配供需双方，高效达成交易',
    icon: 'Connection',
    color: '#67C23A',
    path: '/platform/trading'
  },
  {
    name: '共享制造',
    desc: '盘活闲置产能，降低生产成本',
    icon: 'Tools',
    color: '#E6A23C',
    path: '/platform/manufacturing'
  },
  {
    name: '物流仓储',
    desc: '一站式物流解决方案，仓储资源共享',
    icon: 'Van',
    color: '#F56C6C',
    path: '/platform/logistics'
  },
  {
    name: '金融服务',
    desc: '专业金融支持，助力企业发展',
    icon: 'Money',
    color: '#909399',
    path: '/platform/finance'
  }
]

const handleModuleClick = (path: string) => {
  if (userStore.isLoggedIn) {
    router.push(path)
  } else {
    ElMessage.warning('请先登录后再访问')
    router.push('/login')
  }
}

const handleUserCommand = (command: string) => {
  switch (command) {
    case 'profile':
      dialogVisible.value = true
      break
    case 'settings':
      initSettingsForm()
      settingsDialogVisible.value = true
      break
    case 'logout':
      ElMessageBox.confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        userStore.logout()
        ElMessage.success('已退出登录')
        router.push('/')
      })
      break
  }
}

// 处理立即入驻按钮点击
const handleJoinPlatform = () => {
  if (userStore.isLoggedIn) {
    // 如果已经登录，导航到平台主页面
    router.push('/platform/collective')
  } else {
    // 如果未登录，导航到注册页面
    router.push('/register')
  }
}
</script>

<style scoped>
.home {
  min-height: 100vh;
  background: #f5f7fa;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 50px;
  height: 70px;
  background: #fff;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo .title {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
}

.banner {
  height: 500px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: #fff;
}

.banner-content h1 {
  font-size: 48px;
  margin-bottom: 20px;
}

.banner-content p {
  font-size: 20px;
  margin-bottom: 40px;
  opacity: 0.9;
}

.modules {
  padding: 80px 50px;
}

.section-title {
  text-align: center;
  font-size: 36px;
  color: #303133;
  margin-bottom: 60px;
}

.module-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 30px;
  max-width: 1400px;
  margin: 0 auto;
}

.module-card {
  background: #fff;
  padding: 40px 30px;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: transform 0.3s;
}

.module-card:hover {
  transform: translateY(-10px);
  cursor: pointer;
}

.module-card {
  transition: all 0.3s ease;
}

.module-card h3 {
  font-size: 20px;
  color: #303133;
  margin: 20px 0 10px;
}

.module-card p {
  font-size: 14px;
  color: #606266;
  line-height: 1.6;
}

.footer {
  background: #303133;
  color: #fff;
  text-align: center;
  padding: 30px;
}

@media (max-width: 1200px) {
  .module-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 768px) {
  .module-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .banner-content h1 {
    font-size: 32px;
  }
}

.user-info {
  cursor: pointer;
}

.user-name {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #606266;
  font-size: 14px;
}
</style>

<template>
  <el-container class="main-layout">
    <!-- 侧边栏 -->
    <el-aside width="220px" class="sidebar">
      <div class="logo">
        <el-icon size="28" color="#409EFF"><OfficeBuilding /></el-icon>
        <span>产业互联平台</span>
      </div>
      
      <el-menu
        :default-active="$route.path"
        router
        class="menu"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
      >
        <el-menu-item index="/platform/collective">
          <el-icon><ShoppingCart /></el-icon>
          <span>集采集销</span>
        </el-menu-item>
        
        <el-menu-item index="/platform/trading">
          <el-icon><Connection /></el-icon>
          <span>撮合交易</span>
        </el-menu-item>
        
        <el-menu-item index="/platform/manufacturing">
          <el-icon><Tools /></el-icon>
          <span>共享制造</span>
        </el-menu-item>
        
        <el-menu-item index="/platform/logistics">
          <el-icon><Van /></el-icon>
          <span>物流仓储</span>
        </el-menu-item>
        
        <el-menu-item index="/platform/finance">
          <el-icon><Money /></el-icon>
          <span>金融服务</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <!-- 主内容区 -->
    <el-container>
      <!-- 顶部导航 -->
      <el-header class="header">
        <div class="breadcrumb">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item><el-icon><HomeFilled /></el-icon> <router-link to="/">首页</router-link></el-breadcrumb-item>
            <el-breadcrumb-item>{{ $route.meta.title }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="user-info">
          <el-dropdown @command="handleCommand">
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
      </el-header>

      <!-- 内容区 -->
      <el-main class="main-content">
        <router-view />
      </el-main>
    </el-container>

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
  </el-container>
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

const handleCommand = (command: string) => {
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
        router.push('/login')
      })
      break
  }
}
</script>

<style scoped>
.main-layout {
  min-height: 100vh;
}

.sidebar {
  background-color: #304156;
  position: fixed;
  left: 0;
  top: 0;
  bottom: 0;
  z-index: 100;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
}

.sidebar:hover {
  box-shadow: 2px 0 12px rgba(0, 0, 0, 0.15);
}

.menu {
  border-right: none;
  margin-top: 20px;
  flex: 1;
  overflow-y: auto;
}

.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #fff;
  font-size: 18px;
  font-weight: bold;
  border-bottom: 1px solid #1f2d3d;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
}

.menu {
  border-right: none;
  margin-top: 20px;
}

.menu .el-menu-item {
  height: 50px;
  line-height: 50px;
  margin: 0 10px;
  border-radius: 8px;
  margin-bottom: 8px;
  transition: all 0.3s ease;
}

.menu .el-menu-item:hover {
  background-color: rgba(255, 255, 255, 0.1) !important;
  color: #409EFF !important;
}

.menu .el-menu-item.is-active {
  background-color: rgba(64, 158, 255, 0.2) !important;
  color: #409EFF !important;
  font-weight: 500;
}

.menu .el-menu-item .el-icon {
  margin-right: 12px;
  font-size: 18px;
}

.header {
  background-color: #fff;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  position: fixed;
  top: 0;
  right: 0;
  left: 220px;
  z-index: 99;
  height: 60px;
}

.page-title {
  font-size: 20px;
  font-weight: 500;
  color: #303133;
}

.user-info {
  cursor: pointer;
  padding: 8px 16px;
  border-radius: 20px;
  transition: all 0.3s ease;
}

.user-info:hover {
  background-color: #f5f7fa;
}

.user-name {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #606266;
  font-size: 14px;
  font-weight: 500;
}

.main-content {
  margin-top: 60px;
  margin-left: 220px;
  background-color: #f0f2f5;
  min-height: calc(100vh - 60px);
  padding: 20px;
  transition: all 0.3s ease;
}
</style>

<template>
  <div class="admin-dashboard">
    <!-- 侧边栏 -->
    <el-aside width="220px" class="sidebar">
      <div class="logo">
        <el-icon size="28" color="#409EFF"><Management /></el-icon>
        <span>后台管理系统</span>
      </div>
      
      <el-menu
        :default-active="activeMenu"
        class="menu"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
        @select="handleMenuSelect"
      >
        <el-menu-item index="dashboard">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>
        
        <el-menu-item index="collective">
          <el-icon><ShoppingCart /></el-icon>
          <span>集采集销管理</span>
        </el-menu-item>
        
        <el-menu-item index="trading">
          <el-icon><Link /></el-icon>
          <span>撮合交易管理</span>
        </el-menu-item>
        
        <el-menu-item index="manufacturing">
          <el-icon><Tools /></el-icon>
          <span>共享制造管理</span>
        </el-menu-item>
        
        <el-menu-item index="logistics">
          <el-icon><Van /></el-icon>
          <span>物流仓储管理</span>
        </el-menu-item>
        
        <el-menu-item index="finance">
          <el-icon><Money /></el-icon>
          <span>金融服务管理</span>
        </el-menu-item>
        
        <el-menu-item index="users">
          <el-icon><User /></el-icon>
          <span>用户管理</span>
        </el-menu-item>
        
        <el-menu-item index="settings">
          <el-icon><Setting /></el-icon>
          <span>系统设置</span>
        </el-menu-item>
        
        <el-menu-item index="logout">
          <el-icon><Switch /></el-icon>
          <span>退出登录</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <!-- 主内容区 -->
    <el-container>
      <!-- 顶部导航 -->
      <el-header class="header">
        <div class="breadcrumb">
          <span class="page-title">{{ pageTitle }}</span>
        </div>
        <div class="user-info">
          <el-dropdown @command="handleUserCommand">
            <span class="user-name">
              管理员
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人信息</el-dropdown-item>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <!-- 内容区 -->
      <el-main class="main-content">
        <div v-if="activeMenu === 'dashboard'" class="dashboard-content">
          <h3>欢迎使用后台管理系统</h3>
          <div class="dashboard-stats">
            <el-card class="stat-card">
              <template #header>
                <div class="card-header">
                  <span>用户总数</span>
                </div>
              </template>
              <div class="stat-number">128</div>
            </el-card>
            <el-card class="stat-card">
              <template #header>
                <div class="card-header">
                  <span>集采集销</span>
                </div>
              </template>
              <div class="stat-number">56</div>
            </el-card>
            <el-card class="stat-card">
              <template #header>
                <div class="card-header">
                  <span>撮合交易</span>
                </div>
              </template>
              <div class="stat-number">34</div>
            </el-card>
            <el-card class="stat-card">
              <template #header>
                <div class="card-header">
                  <span>金融服务</span>
                </div>
              </template>
              <div class="stat-number">28</div>
            </el-card>
          </div>
        </div>
        
        <div v-else-if="activeMenu === 'collective'" class="module-content">
          <h3>集采集销管理</h3>
          <!-- 集采集销管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'trading'" class="module-content">
          <h3>撮合交易管理</h3>
          <!-- 撮合交易管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'manufacturing'" class="module-content">
          <h3>共享制造管理</h3>
          <!-- 共享制造管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'logistics'" class="module-content">
          <h3>物流仓储管理</h3>
          <!-- 物流仓储管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'finance'" class="module-content">
          <h3>金融服务管理</h3>
          <!-- 金融服务管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'users'" class="module-content">
          <h3>用户管理</h3>
          <!-- 用户管理内容 -->
        </div>
        
        <div v-else-if="activeMenu === 'settings'" class="module-content">
          <h3>系统设置</h3>
          <!-- 系统设置内容 -->
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Management, HomeFilled, ShoppingCart, Link, 
  Tools, Van, Money, User, Setting, Switch, ArrowDown
} from '@element-plus/icons-vue'

const router = useRouter()
const activeMenu = ref('dashboard')

const pageTitle = computed(() => {
  const titles = {
    dashboard: '首页',
    collective: '集采集销管理',
    trading: '撮合交易管理',
    manufacturing: '共享制造管理',
    logistics: '物流仓储管理',
    finance: '金融服务管理',
    users: '用户管理',
    settings: '系统设置'
  }
  return titles[activeMenu.value as keyof typeof titles] || '首页'
})

const handleMenuSelect = (key: string) => {
  if (key === 'logout') {
    handleLogout()
  } else if (key === 'collective') {
    router.push('/admin/collective')
  } else if (key === 'trading') {
    router.push('/admin/trading')
  } else if (key === 'manufacturing') {
    router.push('/admin/manufacturing')
  } else if (key === 'logistics') {
    router.push('/admin/logistics')
  } else if (key === 'finance') {
    router.push('/admin/finance')
  } else {
    activeMenu.value = key
  }
}

const handleUserCommand = (command: string) => {
  if (command === 'logout') {
    handleLogout()
  }
}

const handleLogout = () => {
  ElMessageBox.confirm('确定要退出登录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    localStorage.removeItem('adminToken')
    ElMessage.success('已退出登录')
    router.push('/admin/login')
  })
}
</script>

<style scoped>
.admin-dashboard {
  min-height: 100vh;
  display: flex;
}

.sidebar {
  background-color: #304156;
  position: fixed;
  left: 0;
  top: 0;
  bottom: 0;
  z-index: 100;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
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
  flex: 1;
  overflow-y: auto;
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
}

.dashboard-content h3,
.module-content h3 {
  margin-bottom: 20px;
  color: #303133;
}

.dashboard-stats {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-number {
  font-size: 32px;
  font-weight: bold;
  color: #409EFF;
  text-align: center;
  margin-top: 20px;
}
</style>
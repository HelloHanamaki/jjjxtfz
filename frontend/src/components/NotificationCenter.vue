<template>
  <div class="notification-center">
    <el-dropdown trigger="click" @command="handleNotificationClick">
      <div class="notification-trigger">
        <el-icon class="notification-icon"><BellFilled /></el-icon>
        <span v-if="unreadCount > 0" class="notification-badge">{{ unreadCount }}</span>
      </div>
      <template #dropdown>
        <el-dropdown-menu>
          <div class="notification-header">
            <span>通知中心</span>
            <el-button v-if="unreadCount > 0" type="text" size="small" @click="markAllAsRead">全部已读</el-button>
          </div>
          <div class="notification-list">
            <el-dropdown-item 
              v-for="notification in notifications" 
              :key="notification.id"
              :command="notification.id"
              :class="{ 'unread': !notification.read }"
            >
              <div class="notification-item">
                <el-icon class="notification-type-icon">
                  <component :is="getNotificationIcon(notification.type)" />
                </el-icon>
                <div class="notification-content">
                  <div class="notification-title">{{ notification.title }}</div>
                  <div class="notification-message">{{ notification.message }}</div>
                  <div class="notification-time">{{ formatDate(notification.time) }}</div>
                </div>
              </div>
            </el-dropdown-item>
            <div v-if="notifications.length === 0" class="no-notifications">
              暂无通知
            </div>
          </div>
        </el-dropdown-menu>
      </template>
    </el-dropdown>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { ElMessage } from 'element-plus'
import {
  BellFilled, 
  WarningFilled, 
  InfoFilled, 
  SuccessFilled, 
  MessageFilled
} from '@element-plus/icons-vue'

interface Notification {
  id: string
  title: string
  message: string
  type: 'info' | 'warning' | 'success' | 'error'
  read: boolean
  time: string
  relatedPage?: string
  relatedId?: string
}

const notifications = ref<Notification[]>([])
const unreadCount = computed(() => notifications.value.filter(n => !n.read).length)
let refreshInterval: number | null = null

const loadNotifications = () => {
  const savedNotifications = localStorage.getItem('notifications')
  if (savedNotifications) {
    notifications.value = JSON.parse(savedNotifications)
  }
}

const saveNotifications = () => {
  localStorage.setItem('notifications', JSON.stringify(notifications.value))
}

const addNotification = (notification: Omit<Notification, 'id' | 'read' | 'time'>) => {
  const newNotification: Notification = {
    ...notification,
    id: Date.now().toString(),
    read: false,
    time: new Date().toISOString()
  }
  
  notifications.value.unshift(newNotification)
  saveNotifications()
  playNotificationSound()
  
  // 限制通知数量
  if (notifications.value.length > 50) {
    notifications.value = notifications.value.slice(0, 50)
    saveNotifications()
  }
}

const markAsRead = (id: string) => {
  const notification = notifications.value.find(n => n.id === id)
  if (notification) {
    notification.read = true
    saveNotifications()
  }
}

const markAllAsRead = () => {
  notifications.value.forEach(n => {
    n.read = true
  })
  saveNotifications()
}

const handleNotificationClick = (id: string) => {
  markAsRead(id)
  const notification = notifications.value.find(n => n.id === id)
  if (notification?.relatedPage) {
    // 这里可以添加跳转到相关页面的逻辑
    ElMessage.info(`跳转到 ${notification.relatedPage}`)
  }
}

const getNotificationIcon = (type: string) => {
  const iconMap: Record<string, any> = {
    info: InfoFilled,
    warning: WarningFilled,
    success: SuccessFilled,
    error: MessageFilled
  }
  return iconMap[type] || InfoFilled
}

const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  const now = new Date()
  const diff = now.getTime() - date.getTime()
  
  if (diff < 60000) {
    return '刚刚'
  } else if (diff < 3600000) {
    return `${Math.floor(diff / 60000)}分钟前`
  } else if (diff < 86400000) {
    return `${Math.floor(diff / 3600000)}小时前`
  } else {
    return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
  }
}

const playNotificationSound = () => {
  // 简单的通知声音
  const audio = new Audio('data:audio/wav;base64,UklGRigAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQQAAAAAAA==')
  audio.play().catch(() => {
    // 忽略自动播放限制错误
  })
}

const checkForNewMessages = () => {
  // 检查待审核项目
  const pendingItems = {
    manufacturing: {
      equipment: localStorage.getItem('pendingEquipment') ? JSON.parse(localStorage.getItem('pendingEquipment') || '[]').length : 0,
      capacity: localStorage.getItem('pendingCapacity') ? JSON.parse(localStorage.getItem('pendingCapacity') || '[]').length : 0,
      technology: localStorage.getItem('pendingTechnology') ? JSON.parse(localStorage.getItem('pendingTechnology') || '[]').length : 0
    },
    logistics: {
      logistics: localStorage.getItem('pendingLogistics') ? JSON.parse(localStorage.getItem('pendingLogistics') || '[]').length : 0,
      warehouse: localStorage.getItem('pendingWarehouse') ? JSON.parse(localStorage.getItem('pendingWarehouse') || '[]').length : 0
    },
    finance: {
      loans: localStorage.getItem('pendingLoans') ? JSON.parse(localStorage.getItem('pendingLoans') || '[]').length : 0,
      insurance: localStorage.getItem('pendingInsurance') ? JSON.parse(localStorage.getItem('pendingInsurance') || '[]').length : 0,
      financing: localStorage.getItem('pendingFinancing') ? JSON.parse(localStorage.getItem('pendingFinancing') || '[]').length : 0
    }
  }
  
  // 计算总待审核数量
  const totalPending = 
    pendingItems.manufacturing.equipment + pendingItems.manufacturing.capacity + pendingItems.manufacturing.technology +
    pendingItems.logistics.logistics + pendingItems.logistics.warehouse +
    pendingItems.finance.loans + pendingItems.finance.insurance + pendingItems.finance.financing
  
  if (totalPending > 0) {
    // 检查是否已经有相同的通知
    const hasPendingNotification = notifications.value.some(n => 
      n.title.includes('待审核项目') && !n.read
    )
    
    if (!hasPendingNotification) {
      addNotification({
        title: '新的待审核项目',
        message: `您有 ${totalPending} 个待审核项目需要处理`,
        type: 'info',
        relatedPage: '/admin/manufacturing'
      })
    }
  }
  
  // 检查新的联系记录
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    const recentContacts = contacts.filter((item: any) => {
      const contactDate = new Date(item.contactDate)
      const now = new Date()
      const diff = now.getTime() - contactDate.getTime()
      return diff < 3600000 // 1小时内的新记录
    })
    
    if (recentContacts.length > 0) {
      const hasContactNotification = notifications.value.some(n => 
        n.title.includes('新的业务洽谈') && !n.read
      )
      
      if (!hasContactNotification) {
        addNotification({
          title: '新的业务洽谈',
          message: `您有 ${recentContacts.length} 条新的业务洽谈记录`,
          type: 'success',
          relatedPage: '/admin/manufacturing'
        })
      }
    }
  }
}

onMounted(() => {
  loadNotifications()
  checkForNewMessages()
  refreshInterval = window.setInterval(() => {
    checkForNewMessages()
  }, 10000) // 每10秒检查一次新消息
})

onUnmounted(() => {
  if (refreshInterval) {
    clearInterval(refreshInterval)
  }
})

// 暴露方法给父组件
defineExpose({
  addNotification,
  markAsRead,
  markAllAsRead
})
</script>

<style scoped>
.notification-center {
  position: relative;
}

.notification-trigger {
  position: relative;
  cursor: pointer;
  padding: 8px;
  border-radius: 50%;
  transition: all 0.3s ease;
}

.notification-trigger:hover {
  background-color: #f5f7fa;
}

.notification-icon {
  font-size: 20px;
  color: #606266;
}

.notification-badge {
  position: absolute;
  top: 0;
  right: 0;
  background-color: #f56c6c;
  color: #fff;
  font-size: 12px;
  font-weight: bold;
  min-width: 18px;
  height: 18px;
  line-height: 18px;
  text-align: center;
  border-radius: 9px;
  padding: 0 6px;
}

.notification-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #ebeef5;
}

.notification-header span {
  font-weight: 500;
  color: #303133;
}

.notification-list {
  max-height: 300px;
  overflow-y: auto;
  min-width: 300px;
}

.notification-item {
  display: flex;
  padding: 12px 16px;
  border-bottom: 1px solid #ebeef5;
  transition: all 0.3s ease;
}

.notification-item:hover {
  background-color: #f5f7fa;
}

.notification-type-icon {
  font-size: 20px;
  margin-right: 12px;
  flex-shrink: 0;
}

.notification-content {
  flex: 1;
  min-width: 0;
}

.notification-title {
  font-weight: 500;
  color: #303133;
  margin-bottom: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.notification-message {
  font-size: 12px;
  color: #606266;
  margin-bottom: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.notification-time {
  font-size: 11px;
  color: #909399;
}

.notification-item.unread {
  background-color: #ecf5ff;
}

.no-notifications {
  padding: 20px;
  text-align: center;
  color: #909399;
  font-size: 14px;
}
</style>
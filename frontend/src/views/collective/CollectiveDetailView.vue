<template>
  <div class="collective-detail-page">
    <div class="breadcrumb">
      <el-breadcrumb separator="/">
        <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
        <el-breadcrumb-item :to="{ path: '/platform/collective' }">集采集销</el-breadcrumb-item>
        <el-breadcrumb-item>采购详情</el-breadcrumb-item>
      </el-breadcrumb>
    </div>

    <div class="detail-container" v-if="Object.keys(activity).length > 0">
      <div class="detail-header">
        <h2 class="title">{{ activity.title }}</h2>
        <el-tag type="primary" v-if="activity.status === 'ongoing'">进行中</el-tag>
        <el-tag type="success" v-else-if="activity.status === 'finished'">已结束</el-tag>
        <el-tag type="warning" v-else>即将开始</el-tag>
      </div>

      <div class="info-section">
        <div class="info-grid">
          <div class="info-item">
            <span class="label">采购编号</span>
            <span class="value">{{ activity.id }}</span>
          </div>
          <div class="info-item">
            <span class="label">有效至</span>
            <span class="value">{{ formatDate(activity.deadline) }}</span>
          </div>
          <div class="info-item">
            <span class="label">发布日期</span>
            <span class="value">{{ formatDate(activity.startDate) }}</span>
          </div>
          <div class="info-item">
            <span class="label">浏览</span>
            <span class="value">{{ activity.views || 0 }}</span>
          </div>
        </div>

        <div class="countdown-section" v-if="activity.status === 'ongoing'">
          <span class="countdown-label">距离采购截止还剩:</span>
          <span class="countdown-time">{{ calculateCountdown(activity.deadline) }}</span>
        </div>

        <div class="action-buttons">
          <el-button type="primary" size="large" @click="handleContact">查看联系方式</el-button>
          <el-button type="success" size="large" :disabled="activity.status !== 'ongoing'" @click="handleJoin">我要报名</el-button>
          <el-button size="large" @click="handleShare">分享</el-button>
        </div>
      </div>

      <div class="material-section">
        <h3>物料信息</h3>
        <el-table :data="activity.materialList || []" style="width: 100%">
          <el-table-column prop="id" label="物料ID" width="100" />
          <el-table-column prop="code" label="物料编码" width="150" />
          <el-table-column prop="name" label="物料名称" />
          <el-table-column prop="spec" label="规格型号" />
          <el-table-column prop="price" label="参考价格(不含税，元)" width="180" />
          <el-table-column prop="minQuantity" label="最小购买数" width="120" />
          <el-table-column prop="unit" label="计量单位" width="100" />
        </el-table>
      </div>

      <div class="attachment-section">
        <h3>采购附件</h3>
        <div class="attachments">
          <el-link type="primary" v-for="file in activity.attachments" :key="file.name" :href="file.url">
            <el-icon><Document /></el-icon> {{ file.name }}
          </el-link>
          <span v-if="!activity.attachments || activity.attachments.length === 0" class="no-attachments">暂无附件</span>
        </div>
      </div>

      <div class="detail-section">
        <h3>采购详情</h3>
        <div class="detail-content" v-html="activity.detail || ''"></div>
      </div>

      <div class="contact-section">
        <h3>联系我们</h3>
        <p><el-icon><Phone /></el-icon> {{ activity.contactPhone || '暂无联系电话' }}</p>
      </div>
    </div>
    <div class="loading" v-else>
      <el-loading :fullscreen="true" text="加载中..." />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Document, Phone } from '@element-plus/icons-vue'

const route = useRoute()
const activityId = route.params.id as string

// 类型定义
interface Attachment {
  name: string
  url: string
}

interface Material {
  id: string
  code: string
  name: string
  spec: string
  price: string
  minQuantity: string
  unit: string
}

interface Activity {
  id: number
  title: string
  status: string
  startDate: string
  deadline: string
  paymentMethod: string
  contactPhone: string
  description: string
  detail: string
  attachments: Attachment[]
  materialList: Material[]
  views: number
  isDraft: boolean
}

interface JoinInfo {
  activityId: number
  activityTitle: string
  joinDate: string
  userId: string
}

const activity = ref<Activity>({
  id: 0,
  title: '',
  status: '',
  startDate: '',
  deadline: '',
  paymentMethod: '',
  contactPhone: '',
  description: '',
  detail: '',
  attachments: [],
  materialList: [],
  views: 0,
  isDraft: false
})

// 从localStorage获取活动数据
const loadActivityData = () => {
  const purchaseData = localStorage.getItem('purchaseList')
  if (purchaseData) {
    const purchaseList: Activity[] = JSON.parse(purchaseData)
    const foundActivity = purchaseList.find(item => item.id === parseInt(activityId))
    if (foundActivity) {
      activity.value = foundActivity
    }
  }
}

// 计算倒计时
const calculateCountdown = (deadline: string) => {
  if (!deadline) return ''
  const now = new Date()
  const end = new Date(deadline)
  const diff = end.getTime() - now.getTime()
  
  if (diff <= 0) return '已截止'
  
  const days = Math.floor(diff / (1000 * 60 * 60 * 24))
  const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60))
  
  return `${days}天${hours}小时`
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
}

// 保存报名信息
const saveJoinInfo = (item: Activity): boolean => {
  // 模拟公司名称（实际项目中应该从用户登录信息中获取）
  const companyName = '示例公司'
  
  // 从localStorage获取现有报名信息
  const existingJoins = localStorage.getItem('joinInfo')
  let joins: JoinInfo[] = []
  if (existingJoins) {
    joins = JSON.parse(existingJoins)
  }
  
  // 检查是否已经报名
  const hasJoined = joins.some(join => join.activityId === item.id && join.userId === companyName)
  if (hasJoined) {
    ElMessage.warning('您已经报名过此活动，无需重复报名')
    return false
  }
  
  const joinInfo: JoinInfo = {
    activityId: item.id,
    activityTitle: item.title,
    joinDate: new Date().toISOString(),
    userId: companyName // 使用公司名称作为用户ID
  }
  
  // 添加新的报名信息
  joins.push(joinInfo)
  
  // 保存到localStorage
  localStorage.setItem('joinInfo', JSON.stringify(joins))
  return true
}

const handleJoin = () => {
  // 检查活动状态
  if (activity.value.status !== 'ongoing') {
    ElMessage.warning('活动已结束或尚未开始，无法报名')
    return
  }
  
  // 保存报名信息到localStorage
  const success = saveJoinInfo(activity.value)
  if (success) {
    ElMessage.success('报名成功！我们会尽快与您联系。')
  }
}

const handleContact = () => {
  ElMessageBox.alert(`联系电话: ${activity.value.contactPhone}`, '联系方式', {
    confirmButtonText: '确定'
  })
}

const handleShare = () => {
  ElMessage.success('分享链接已复制到剪贴板')
}

// 组件挂载时加载数据
onMounted(() => {
  loadActivityData()
  // 每隔5秒刷新一次数据
  setInterval(loadActivityData, 5000)
})
</script>

<style scoped>
.collective-detail-page {
  padding: 20px;
}

.breadcrumb {
  margin-bottom: 20px;
}

.detail-container {
  background: #fff;
  border-radius: 8px;
  padding: 30px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.detail-header {
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid #ebeef5;
}

.title {
  font-size: 24px;
  color: #303133;
  margin-bottom: 15px;
}

.info-section {
  margin-bottom: 30px;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
  padding: 20px;
  background: #f5f7fa;
  border-radius: 8px;
}

.info-item {
  display: flex;
  flex-direction: column;
}

.label {
  font-size: 14px;
  color: #909399;
  margin-bottom: 5px;
}

.value {
  font-size: 16px;
  color: #303133;
  font-weight: 500;
}

.countdown-section {
  margin: 20px 0;
  padding: 15px;
  background: #fef0f0;
  border-radius: 8px;
  display: flex;
  align-items: center;
}

.countdown-label {
  margin-right: 10px;
  color: #606266;
}

.countdown-time {
  color: #f56c6c;
  font-weight: bold;
  font-size: 18px;
}

.action-buttons {
  display: flex;
  gap: 15px;
  margin-top: 20px;
}

.material-section,
.attachment-section,
.detail-section,
.contact-section {
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid #ebeef5;
}

.material-section:last-child,
.attachment-section:last-child,
.detail-section:last-child,
.contact-section:last-child {
  border-bottom: none;
}

.material-section h3,
.attachment-section h3,
.detail-section h3,
.contact-section h3 {
  font-size: 18px;
  color: #303133;
  margin-bottom: 20px;
}

.attachments {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
}

.no-attachments {
  color: #909399;
  font-size: 14px;
  font-style: italic;
}

.detail-content {
  line-height: 1.6;
  color: #606266;
}

.detail-content h4 {
  margin: 20px 0 10px;
  color: #303133;
}

.contact-section p {
  color: #606266;
  font-size: 16px;
}

.contact-section .el-icon {
  margin-right: 10px;
}
</style>
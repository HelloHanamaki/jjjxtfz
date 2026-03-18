<template>
  <div class="sale-detail-page">
    <div class="breadcrumb">
      <el-breadcrumb separator="/">
        <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
        <el-breadcrumb-item :to="{ path: '/platform/collective' }">集采集销</el-breadcrumb-item>
        <el-breadcrumb-item>销售详情</el-breadcrumb-item>
      </el-breadcrumb>
    </div>

    <div class="detail-container" v-if="Object.keys(activity).length > 0">
      <div class="detail-header">
        <h2 class="title">{{ activity.title }}</h2>
        <el-tag type="primary" v-if="activity.status === 'ongoing'">进行中</el-tag>
        <el-tag type="success" v-else-if="activity.status === 'finished'">已结束</el-tag>
      </div>

      <div class="info-section">
        <div class="info-grid">
          <div class="info-item">
            <span class="label">销售编号</span>
            <span class="value">{{ activity.id }}</span>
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

        <div class="action-buttons">
          <el-button type="primary" size="large" @click="handleContact">业务洽谈</el-button>
          <el-button size="large" @click="handleShare">分享</el-button>
        </div>
      </div>

      <div class="product-section">
        <h3>商品信息</h3>
        <el-table :data="activity.productList || []" style="width: 100%">
          <el-table-column prop="id" label="商品ID" width="100" />
          <el-table-column prop="name" label="商品名称" />
          <el-table-column prop="spec" label="规格型号" />
          <el-table-column prop="quantity" label="数量" width="120" />
          <el-table-column prop="minPrice" label="最低售价" width="120" />
          <el-table-column prop="unit" label="计量单位" width="100" />
        </el-table>
      </div>

      <div class="info-details">
        <h3>销售详情</h3>
        <div class="detail-item">
          <span class="label">付款方式:</span>
          <span class="value">{{ activity.paymentMethod || '暂无信息' }}</span>
        </div>
        <div class="detail-item">
          <span class="label">是否可协商:</span>
          <span class="value">{{ activity.negotiable ? '是' : '否' }}</span>
        </div>
      </div>

      <div class="description-section">
        <h3>详细描述</h3>
        <div class="description-content" v-html="activity.detail || ''"></div>
      </div>

      <div class="attachment-section">
        <h3>销售附件</h3>
        <div class="attachments">
          <el-link type="primary" v-for="file in activity.attachments" :key="file.name" :href="file.url">
            <el-icon><Document /></el-icon> {{ file.name }}
          </el-link>
          <span v-if="!activity.attachments || activity.attachments.length === 0" class="no-attachments">暂无附件</span>
        </div>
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

interface Product {
  id: string
  name: string
  spec: string
  quantity: string
  minPrice: string
  unit: string
}

interface Activity {
  id: number
  title: string
  status: string
  startDate: string
  paymentMethod: string
  negotiable: boolean
  contactPhone: string
  description: string
  detail: string
  attachments: Attachment[]
  productList: Product[]
  productInfo: string
  views: number
  isDraft: boolean
}

const activity = ref<Activity>({
  id: 0,
  title: '',
  status: '',
  startDate: '',
  paymentMethod: '',
  negotiable: false,
  contactPhone: '',
  description: '',
  detail: '',
  attachments: [],
  productList: [],
  productInfo: '',
  views: 0,
  isDraft: false
})

// 从localStorage获取活动数据
const loadActivityData = () => {
  const saleData = localStorage.getItem('saleList')
  if (saleData) {
    const saleList: Activity[] = JSON.parse(saleData)
    const foundActivity = saleList.find(item => item.id === parseInt(activityId))
    if (foundActivity) {
      activity.value = foundActivity
    }
  }
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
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
.sale-detail-page {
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

.action-buttons {
  display: flex;
  gap: 15px;
  margin-top: 20px;
}

.product-section,
.info-details,
.description-section,
.attachment-section,
.contact-section {
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid #ebeef5;
}

.product-section:last-child,
.info-details:last-child,
.description-section:last-child,
.attachment-section:last-child,
.contact-section:last-child {
  border-bottom: none;
}

.product-section h3,
.info-details h3,
.description-section h3,
.attachment-section h3,
.contact-section h3 {
  font-size: 18px;
  color: #303133;
  margin-bottom: 20px;
}

.detail-item {
  margin-bottom: 10px;
  display: flex;
  align-items: center;
}

.detail-item .label {
  width: 100px;
  margin-bottom: 0;
}

.description-content {
  line-height: 1.6;
  color: #606266;
}

.description-content h4 {
  margin: 20px 0 10px;
  color: #303133;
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

.contact-section p {
  color: #606266;
  font-size: 16px;
}

.contact-section .el-icon {
  margin-right: 10px;
}
</style>
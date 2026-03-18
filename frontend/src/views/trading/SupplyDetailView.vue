<template>
  <div class="supply-detail">
    <el-card class="detail-card">
      <template #header>
        <div class="card-header">
          <h3>{{ supplyItem.name }}</h3>
          <el-tag :type="supplyItem.status === '上架中' ? 'success' : 'info'"> {{ supplyItem.status }}</el-tag>
        </div>
      </template>
      
      <div class="detail-info">
        <div class="info-section">
          <h4>基本信息</h4>
          <div class="info-item">
            <span class="label">商品分类：</span>
            <span>{{ getCategoryLabel(supplyItem.category) }}</span>
          </div>
          <div class="info-item">
            <span class="label">商品状态：</span>
            <span>{{ getProductStatusLabel(supplyItem.productStatus) }}</span>
          </div>
          <div class="info-item">
            <span class="label">规格：</span>
            <span>{{ supplyItem.spec }}</span>
          </div>
          <div class="info-item">
            <span class="label">价格：</span>
            <span class="price">¥{{ supplyItem.price }} 元</span>
          </div>
          <div class="info-item">
            <span class="label">库存：</span>
            <span>{{ supplyItem.stock }}</span>
          </div>
          <div class="info-item">
            <span class="label">交货地：</span>
            <span>{{ supplyItem.deliveryLocation }}</span>
          </div>
          <div class="info-item">
            <span class="label">付款方式：</span>
            <span>{{ supplyItem.paymentMethod }}</span>
          </div>
          <div class="info-item">
            <span class="label">发布公司：</span>
            <span class="company">{{ supplyItem.companyName }}</span>
          </div>
          <div class="info-item">
            <span class="label">联系人：</span>
            <span>{{ supplyItem.contactName }}</span>
          </div>
          <div class="info-item">
            <span class="label">联系电话：</span>
            <span>{{ supplyItem.contactPhone }}</span>
          </div>
        </div>
        
        <div class="info-section" v-if="supplyItem.description">
          <h4>商品详情</h4>
          <div class="description">
            {{ supplyItem.description }}
          </div>
        </div>
        
        <div class="info-section" v-if="supplyItem.attachments?.length">
          <h4>相关附件</h4>
          <div class="attachments">
            <el-link type="primary" v-for="file in supplyItem.attachments" :key="file.name" :href="file.url">
              <el-icon><Document /></el-icon> {{ file.name }}
            </el-link>
          </div>
        </div>
      </div>
      
      <div class="card-footer">
        <el-button type="primary" @click="contactSupplier">
          联系洽谈
        </el-button>
        <el-button @click="goBack">
          返回列表
        </el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

interface Attachment {
  name: string
  url: string
}

interface SupplyItem {
  id: number
  name: string
  spec: string
  price: string
  stock: string
  deliveryLocation: string
  paymentMethod: string
  category: string
  productStatus: string
  status: string
  companyName: string
  contactName: string
  contactPhone: string
  description?: string
  attachments: Attachment[]
}

const route = useRoute()
const router = useRouter()
const supplyItem = ref<SupplyItem>({
  id: 0,
  name: '',
  spec: '',
  price: '',
  stock: '',
  deliveryLocation: '',
  paymentMethod: '',
  category: '',
  productStatus: '',
  status: '',
  companyName: '',
  contactName: '',
  contactPhone: '',
  attachments: []
})

// 获取分类标签
const getCategoryLabel = (value: string) => {
  const categoryMap: Record<string, string> = {
    'raw': '原材料',
    'equipment': '设备',
    'product': '成品'
  }
  return categoryMap[value] || value
}

// 获取商品状态标签
const getProductStatusLabel = (value: string) => {
  const statusMap: Record<string, string> = {
    'spot': '现货',
    'futures': '期货',
    'custom': '定制'
  }
  return statusMap[value] || value
}

// 加载商品详情
const loadSupplyDetail = () => {
  const id = Number(route.params.id)
  const supplyData = localStorage.getItem('supplyList')
  if (supplyData) {
    const supplies = JSON.parse(supplyData)
    const item = supplies.find((s: SupplyItem) => s.id === id)
    if (item) {
      supplyItem.value = item
    } else {
      ElMessage.error('商品不存在')
      router.push('/platform/trading')
    }
  }
}

// 联系供应商
const contactSupplier = () => {
  ElMessage.success('已提交洽谈请求，我们将尽快与您联系')
}

// 返回列表
const goBack = () => {
  router.push('/platform/trading')
}

onMounted(() => {
  loadSupplyDetail()
})
</script>

<style scoped>
.supply-detail {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h3 {
  font-size: 24px;
  color: #303133;
  margin: 0;
}

.detail-info {
  margin: 30px 0;
}

.info-section {
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid #ebeef5;
}

.info-section:last-child {
  border-bottom: none;
}

.info-section h4 {
  font-size: 18px;
  color: #303133;
  margin: 0 0 15px 0;
}

.info-item {
  display: flex;
  margin-bottom: 12px;
  align-items: flex-start;
}

.label {
  width: 100px;
  font-weight: bold;
  color: #606266;
  flex-shrink: 0;
}

.price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
}

.company {
  color: #409EFF;
}

.description {
  line-height: 1.6;
  color: #606266;
}

.attachments {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.card-footer {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-top: 30px;
}
</style>
<template>
  <div class="manufacturing-detail">
    <el-card class="detail-card">
      <template #header>
        <div class="card-header">
          <h2>{{ title }}</h2>
          <el-button type="primary" @click="goBack">返回列表</el-button>
        </div>
      </template>
      
      <div v-if="loading" class="loading">
        <el-icon class="is-loading"><Loading /></el-icon>
        <span>加载中...</span>
      </div>
      
      <div v-else-if="!item" class="error">
        <el-icon><Warning /></el-icon>
        <span>未找到相关信息</span>
      </div>
      
      <div v-else class="detail-content">
        <div class="info-section">
          <h3>基本信息</h3>
          <el-descriptions :column="2" border>
            <el-descriptions-item v-for="(value, key) in item" :key="key" :label="getLabel(key)">
              <template v-if="key === 'attachments'">
                <span v-if="Array.isArray(value) && value.length">已上传文件</span>
                <span v-else>无附件</span>
              </template>
              <template v-else-if="key === 'available'">
                {{ value === 'available' ? '可用' : '不可用' }}
              </template>
              <template v-else>
                {{ value }}
              </template>
            </el-descriptions-item>
          </el-descriptions>
        </div>
        
        <div v-if="item.attachments && item.attachments.length" class="attachments-section">
          <h3>相关文件</h3>
          <div class="attachments">
            <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
              <el-icon><Document /></el-icon> {{ file.name }}
            </el-link>
          </div>
        </div>
        
        <div class="action-section">
          <el-button type="primary" @click="contactService">
            {{ actionButtonText }}
          </el-button>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const loading = ref(true)
const item = ref<any>(null)

const detailType = computed(() => route.params.type as string)
const id = computed(() => Number(route.params.id))

const title = computed(() => {
  switch (detailType.value) {
    case 'equipment': return '设备共享详情'
    case 'capacity': return '产能共享详情'
    case 'technology': return '技术共享详情'
    default: return '详情'
  }
})

const actionButtonText = computed(() => {
  switch (detailType.value) {
    case 'equipment': return '预约使用'
    case 'capacity': return '下单生产'
    case 'technology': return '咨询合作'
    default: return '联系服务'
  }
})

const getLabel = (key: string) => {
  const labelMap: Record<string, string> = {
    id: 'ID',
    name: '设备名称',
    model: '设备型号',
    specification: '设备规格',
    location: '所在地',
    rent: '租金',
    availableTime: '可使用时间',
    status: '状态',
    companyName: '公司名称',
    contactName: '联系人',
    process: '工艺名称',
    processType: '工艺类型',
    capacity: '产能',
    deliveryTime: '交期',
    price: '报价',
    qualityStandard: '质量标准',
    title: '技术标题',
    field: '技术领域',
    maturity: '技术成熟度',
    application: '应用场景',
    consultationFee: '咨询费用',
    description: '详情描述',
    contactPhone: '联系电话',
    createTime: '创建时间',
    available: '可用状态'
  }
  return labelMap[key] || key
}

const loadData = () => {
  loading.value = true
  
  // 模拟从localStorage加载数据
  setTimeout(() => {
    let dataList: any[] = []
    
    switch (detailType.value) {
      case 'equipment':
        dataList = JSON.parse(localStorage.getItem('equipmentList') || '[]')
        break
      case 'capacity':
        dataList = JSON.parse(localStorage.getItem('capacityList') || '[]')
        break
      case 'technology':
        dataList = JSON.parse(localStorage.getItem('technologyList') || '[]')
        break
    }
    
    item.value = dataList.find(item => item.id === id.value)
    loading.value = false
  }, 500)
}

const goBack = () => {
  router.push('/platform/manufacturing')
}

const contactService = () => {
  if (!item.value) return
  
  // 获取用户信息
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  const contactName = userInfo ? JSON.parse(userInfo).contact_name || '联系人' : '联系人'
  const contactPhone = userInfo ? JSON.parse(userInfo).contact_phone || '联系电话' : '联系电话'
  
  // 保存洽谈信息到localStorage
  const contactInfo = localStorage.getItem('contactInfo')
  const contacts = contactInfo ? JSON.parse(contactInfo) : []
  
  contacts.push({
    activityId: item.value.id,
    activityTitle: item.value.name || item.value.process || item.value.title,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: detailType.value
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交请求，我们将尽快与您联系')
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.manufacturing-detail {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h2 {
  margin: 0;
  font-size: 20px;
  color: #303133;
}

.loading, .error {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #606266;
}

.loading .el-icon,
.error .el-icon {
  font-size: 32px;
  margin-right: 10px;
}

.detail-content {
  margin-top: 20px;
}

.info-section {
  margin-bottom: 30px;
}

.info-section h3 {
  margin-bottom: 15px;
  color: #303133;
}

.attachments-section {
  margin-bottom: 30px;
}

.attachments-section h3 {
  margin-bottom: 15px;
  color: #303133;
}

.attachments {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
}

.action-section {
  margin-top: 30px;
  text-align: center;
}
</style>
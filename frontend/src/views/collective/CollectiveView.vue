<template>
  <div class="collective-page">
    <el-tabs v-model="activeTab" type="border-card">
      <!-- 集采模块 -->
      <el-tab-pane label="集采中心" name="purchase">
        <div class="tab-header">
          <h3>集中采购</h3>
          <p class="desc">多个买家抱团，向供应商统一采购，获得更低价格</p>
        </div>
        
        <div class="activity-list">
          <el-card 
            v-for="item in purchaseList" 
            :key="item.id" 
            class="activity-card"
            @click="router.push(`/platform/collective/${item.id}`)"
          >
            <div class="card-header">
              <el-tag type="primary" v-if="item.status === 'ongoing'">进行中</el-tag>
              <el-tag type="success" v-else-if="item.status === 'finished'">已结束</el-tag>
              <el-tag type="warning" v-else>即将开始</el-tag>
              <span class="countdown" v-if="item.status === 'ongoing' && item.deadline">
                距截止: {{ calculateCountdown(item.deadline) }}
              </span>
            </div>
            
            <h4 class="title">{{ item.title }}</h4>
            
            <div class="info-row">
              <span><el-icon><Calendar /></el-icon> 发起日期: {{ formatDate(item.startDate) }}</span>
              <span><el-icon><Timer /></el-icon> 报名截止: {{ formatDate(item.deadline) }}</span>
            </div>
            
            <div class="info-row">
              <span><el-icon><Money /></el-icon> 付款方式: {{ item.paymentMethod }}</span>
            </div>
            
            <p class="description">{{ item.description }}</p>
            
            <div class="attachments">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
              <span v-if="!item.attachments || item.attachments.length === 0" class="no-attachments">暂无附件</span>
            </div>
            
            <div class="card-footer">
              <div class="contact">
                <p><el-icon><Phone /></el-icon> 联系我们: {{ item.contactPhone }}</p>
              </div>
              <el-button 
                v-if="item.status === 'ongoing' && calculateCountdown(item.deadline) !== '已截止'"
                type="primary" 
                @click.stop="handleJoin(item)"
              >
                一键报名
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 集销模块 -->
      <el-tab-pane label="集销中心" name="sale">
        <div class="tab-header">
          <h3>集中销售</h3>
          <p class="desc">多个卖家把同类商品集中给平台统一销售</p>
        </div>
        
        <div class="activity-list">
          <el-card 
            v-for="item in saleList" 
            :key="item.id" 
            class="activity-card"
            @click="router.push(`/platform/sale/${item.id}`)"
          >
            <div class="card-header">
              <el-tag type="primary" v-if="item.status === 'ongoing'">进行中</el-tag>
              <el-tag type="success" v-else-if="item.status === 'finished'">已结束</el-tag>
            </div>
            
            <h4 class="title">{{ item.title }}</h4>
            
            <div class="product-info">
              <p><strong>商品信息:</strong> {{ item.productInfo || '暂无信息' }}</p>
              <p><strong>数量:</strong> {{ item.quantity || '暂无信息' }}</p>
              <p><strong>最低售价:</strong> {{ item.minPrice || '暂无信息' }} {{ item.negotiable ? '(可协商)' : '' }}</p>
              <p><strong>付款方式:</strong> {{ item.paymentMethod || '暂无信息' }}</p>
            </div>
            
            <p class="description">{{ item.description }}</p>
            
            <div class="attachments">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
              <span v-if="!item.attachments || item.attachments.length === 0" class="no-attachments">暂无附件</span>
            </div>
            
            <div class="card-footer">
              <div class="contact">
                <p><el-icon><Phone /></el-icon> 联系我们: {{ item.contactPhone }}</p>
              </div>
              <el-button 
                v-if="item.status === 'ongoing'"
                type="primary" 
                @click.stop="handleContact(item)"
              >
                业务洽谈
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Calendar, Timer, Money, Phone, Document } from '@element-plus/icons-vue'

const router = useRouter()

const activeTab = ref('purchase')

// 类型定义
interface Attachment {
  name: string
  url: string
}

interface JoinInfo {
  activityId: number
  activityTitle: string
  joinDate: string
  userId: string
}

interface ContactInfo {
  activityId: number
  activityTitle: string
  contactDate: string
  userId: string
  contactName: string
  contactPhone: string
}

interface PurchaseItem {
  id: number
  title: string
  status: string
  startDate: string
  deadline: string
  countdown: string
  paymentMethod: string
  description: string
  attachments: Attachment[]
  contactPhone: string
}

interface SaleItem {
  id: number
  title: string
  status: string
  startDate: string
  productInfo: string
  quantity: string
  minPrice: string
  negotiable: boolean
  paymentMethod: string
  description: string
  attachments: Attachment[]
  contactPhone: string
}

// 从localStorage获取集采数据
const purchaseList = ref<PurchaseItem[]>([])

// 从localStorage获取集销数据
const saleList = ref<SaleItem[]>([])

// 加载数据
const loadData = () => {
  // 获取集采数据
  const purchaseData = localStorage.getItem('purchaseList')
  if (purchaseData) {
    purchaseList.value = JSON.parse(purchaseData)
  } else {
    // 默认数据
    purchaseList.value = [
      {
        id: 1,
        title: '钢材集中采购活动 - 2024年第一季度',
        status: 'ongoing',
        startDate: '2024-01-15',
        deadline: '2024-02-15',
        countdown: '15天08小时',
        paymentMethod: '货到付款/月结',
        description: '本次集中采购面向建筑行业，采购优质钢材，预计总量5000吨，欢迎有资质的供应商参与报价。',
        attachments: [
          { name: '采购需求清单.pdf', url: '#' },
          { name: '供应商资质要求.docx', url: '#' }
        ],
        contactPhone: '400-888-8888'
      },
      {
        id: 2,
        title: '办公设备集中采购',
        status: 'ongoing',
        startDate: '2024-01-10',
        deadline: '2024-01-30',
        countdown: '5天12小时',
        paymentMethod: '预付30%，验收后付尾款',
        description: '采购电脑、打印机、投影仪等办公设备，要求品牌正品，提供3年质保。',
        attachments: [
          { name: '设备清单.xlsx', url: '#' }
        ],
        contactPhone: '400-888-8889'
      }
    ]
  }

  // 获取集销数据
  const saleData = localStorage.getItem('saleList')
  if (saleData) {
    saleList.value = JSON.parse(saleData)
  } else {
    // 默认数据
    saleList.value = [
      {
        id: 1,
        title: '农产品集中销售 - 新鲜水果专场',
        status: 'ongoing',
        startDate: '2024-01-20',
        productInfo: '苹果、橙子、猕猴桃等新鲜水果',
        quantity: '10000斤',
        minPrice: '3.5元/斤',
        negotiable: true,
        paymentMethod: '现款现货',
        description: '优质农产品集中销售，产地直供，品质保证，欢迎批发商采购。',
        attachments: [
          { name: '产品图片.zip', url: '#' },
          { name: '质检报告.pdf', url: '#' }
        ],
        contactPhone: '400-888-8890'
      }
    ]
  }
}

// 组件挂载时加载数据
onMounted(() => {
  loadData()
  // 每隔5秒刷新一次数据
  setInterval(loadData, 5000)
})

const handleJoin = (item: PurchaseItem | SaleItem) => {
  // 检查活动状态
  if (item.status !== 'ongoing') {
    ElMessage.warning('活动已结束或尚未开始，无法报名')
    return
  }
  
  // 保存报名信息到localStorage
  const success = saveJoinInfo(item)
  if (success) {
    ElMessage.success(`已成功报名参加: ${item.title}`)
  }
}

const handleContact = (item: PurchaseItem | SaleItem) => {
  // 检查活动状态
  if (item.status !== 'ongoing') {
    ElMessage.warning('活动已结束，无法进行业务洽谈')
    return
  }
  
  // 保存业务洽谈记录到localStorage
  const success = saveContactInfo(item)
  if (success) {
    ElMessage.success(`已提交业务洽谈请求，我们会尽快与您联系: ${item.title}`)
  }
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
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

// 保存报名信息
const saveJoinInfo = (item: PurchaseItem | SaleItem): boolean => {
  // 从用户登录信息中获取公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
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

// 保存业务洽谈信息
const saveContactInfo = (item: PurchaseItem | SaleItem): boolean => {
  // 模拟公司名称、联系人和手机号（实际项目中应该从用户登录信息中获取）
  const companyName = '示例公司'
  const contactName = '张先生'
  const contactPhone = '138****8888'
  
  // 从localStorage获取现有洽谈信息
  const existingContacts = localStorage.getItem('contactInfo')
  let contacts: ContactInfo[] = []
  if (existingContacts) {
    contacts = JSON.parse(existingContacts)
  }
  
  // 检查是否已经提交过洽谈请求
  const hasContacted = contacts.some(contact => contact.activityId === item.id && contact.userId === companyName)
  if (hasContacted) {
    ElMessage.warning('您已经提交过业务洽谈请求，我们会尽快与您联系')
    return false
  }
  
  const contactInfo: ContactInfo = {
    activityId: item.id,
    activityTitle: item.title,
    contactDate: new Date().toISOString(),
    userId: companyName, // 使用公司名称作为用户ID
    contactName: contactName,
    contactPhone: contactPhone
  }
  
  // 添加新的洽谈信息
  contacts.push(contactInfo)
  
  // 保存到localStorage
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  return true
}
</script>

<style scoped>
.collective-page {
  padding: 20px;
}

.tab-header {
  margin-bottom: 20px;
}

.tab-header h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 8px;
}

.tab-header .desc {
  color: #909399;
  font-size: 14px;
}

.activity-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(500px, 1fr));
  gap: 20px;
}

.activity-card {
  transition: transform 0.3s;
  cursor: pointer;
}

.activity-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
}

.activity-card .el-button {
  cursor: pointer;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.countdown {
  color: #f56c6c;
  font-weight: bold;
}

.title {
  font-size: 18px;
  color: #303133;
  margin-bottom: 15px;
}

.info-row {
  display: flex;
  gap: 30px;
  margin-bottom: 10px;
  color: #606266;
  font-size: 14px;
}

.info-row .el-icon {
  margin-right: 5px;
}

.description {
  color: #606266;
  line-height: 1.6;
  margin: 15px 0;
  padding: 10px;
  background: #f5f7fa;
  border-radius: 4px;
}

.attachments {
  margin: 15px 0;
}

.attachments .el-link {
  margin-right: 15px;
}

.no-attachments {
  color: #909399;
  font-size: 14px;
  font-style: italic;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 20px;
  padding-top: 15px;
  border-top: 1px solid #ebeef5;
}

.contact {
  color: #909399;
  font-size: 14px;
}

.product-info {
  margin: 15px 0;
}

.product-info p {
  margin-bottom: 8px;
  color: #606266;
}
</style>

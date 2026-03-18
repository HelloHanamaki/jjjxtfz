<template>
  <div class="admin-dashboard">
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

    <el-container>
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

      <el-main class="main-content">
        <div class="manufacturing-management">
          <h3>共享制造管理</h3>
          <el-tabs v-model="activeTab" type="border-card">
            <el-tab-pane :label="`设备共享审核 ${pendingEquipment.length > 0 ? `(${pendingEquipment.length})` : ''}`" name="equipment-audit">
              <el-table :data="pendingEquipment" style="width: 100%">
                <el-table-column prop="name" label="设备名称" />
                <el-table-column prop="model" label="设备型号" width="120" />
                <el-table-column prop="location" label="所在地" width="150" />
                <el-table-column prop="rent" label="租金" width="100" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewEquipmentDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveEquipment(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectEquipment(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane :label="`产能共享审核 ${pendingCapacity.length > 0 ? `(${pendingCapacity.length})` : ''}`" name="capacity-audit">
              <el-table :data="pendingCapacity" style="width: 100%">
                <el-table-column prop="process" label="工艺名称" />
                <el-table-column prop="processType" label="工艺类型" width="120" />
                <el-table-column prop="capacity" label="产能" width="100" />
                <el-table-column prop="price" label="报价" width="100" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewCapacityDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveCapacity(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectCapacity(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane :label="`技术共享审核 ${pendingTechnology.length > 0 ? `(${pendingTechnology.length})` : ''}`" name="technology-audit">
              <el-table :data="pendingTechnology" style="width: 100%">
                <el-table-column prop="title" label="技术标题" />
                <el-table-column prop="field" label="技术领域" width="120" />
                <el-table-column prop="consultationFee" label="咨询费用" width="120" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewTechnologyDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveTechnology(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectTechnology(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布设备" name="published-equipment">
              <el-table :data="publishedEquipment" style="width: 100%">
                <el-table-column prop="name" label="设备名称" />
                <el-table-column prop="model" label="设备型号" width="120" />
                <el-table-column prop="location" label="所在地" width="150" />
                <el-table-column prop="rent" label="租金" width="100" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewEquipmentDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removePublishedEquipment(scope.row.id)">下架</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布产能" name="published-capacity">
              <el-table :data="publishedCapacity" style="width: 100%">
                <el-table-column prop="process" label="工艺名称" />
                <el-table-column prop="processType" label="工艺类型" width="120" />
                <el-table-column prop="capacity" label="产能" width="100" />
                <el-table-column prop="price" label="报价" width="100" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewCapacityDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removePublishedCapacity(scope.row.id)">下架</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布技术" name="published-technology">
              <el-table :data="publishedTechnology" style="width: 100%">
                <el-table-column prop="title" label="技术标题" />
                <el-table-column prop="field" label="技术领域" width="120" />
                <el-table-column prop="consultationFee" label="咨询费用" width="120" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewTechnologyDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removePublishedTechnology(scope.row.id)">下架</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="业务洽谈记录" name="contact-records">
              <el-table :data="contactRecords" style="width: 100%">
                <el-table-column prop="activityTitle" label="活动名称" />
                <el-table-column prop="userId" label="联系公司" width="150" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="contactDate" label="联系时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.contactDate) }}
                  </template>
                </el-table-column>
                <el-table-column prop="type" label="类型" width="100">
                  <template #default="scope">
                    {{ getTypeLabel(scope.row.type) }}
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 设备详情对话框 -->
            <el-dialog v-model="showEquipmentDialog" title="设备共享详情" width="800px">
              <div v-if="selectedEquipment" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="设备名称">{{ selectedEquipment.name }}</el-descriptions-item>
                  <el-descriptions-item label="设备型号">{{ selectedEquipment.model }}</el-descriptions-item>
                  <el-descriptions-item label="设备规格">{{ selectedEquipment.specification }}</el-descriptions-item>
                  <el-descriptions-item label="所在地">{{ selectedEquipment.location }}</el-descriptions-item>
                  <el-descriptions-item label="租金">{{ selectedEquipment.rent }}</el-descriptions-item>
                  <el-descriptions-item label="可使用时间">{{ formatDate(selectedEquipment.availableTime) }}</el-descriptions-item>
                  <el-descriptions-item label="详情公告" v-if="selectedEquipment.description">
                    <div class="description">{{ selectedEquipment.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedEquipment.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedEquipment.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedEquipment.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedEquipment.createTime) }}</el-descriptions-item>
                  <el-descriptions-item label="附件" v-if="selectedEquipment.attachments && selectedEquipment.attachments.length">
                    <div class="attachments">
                      <el-link type="primary" v-for="file in selectedEquipment.attachments" :key="file.name" :href="file.url">
                        <el-icon><Document /></el-icon> {{ file.name }}
                      </el-link>
                    </div>
                  </el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 产能详情对话框 -->
            <el-dialog v-model="showCapacityDialog" title="产能共享详情" width="800px">
              <div v-if="selectedCapacity" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="工艺名称">{{ selectedCapacity.process }}</el-descriptions-item>
                  <el-descriptions-item label="工艺类型">{{ selectedCapacity.processType }}</el-descriptions-item>
                  <el-descriptions-item label="产能">{{ selectedCapacity.capacity }}</el-descriptions-item>
                  <el-descriptions-item label="交期">{{ selectedCapacity.deliveryTime }}</el-descriptions-item>
                  <el-descriptions-item label="报价">{{ selectedCapacity.price }}</el-descriptions-item>
                  <el-descriptions-item label="质量标准">{{ selectedCapacity.qualityStandard }}</el-descriptions-item>
                  <el-descriptions-item label="详情公告" v-if="selectedCapacity.description">
                    <div class="description">{{ selectedCapacity.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedCapacity.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedCapacity.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedCapacity.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedCapacity.createTime) }}</el-descriptions-item>
                  <el-descriptions-item label="附件" v-if="selectedCapacity.attachments && selectedCapacity.attachments.length">
                    <div class="attachments">
                      <el-link type="primary" v-for="file in selectedCapacity.attachments" :key="file.name" :href="file.url">
                        <el-icon><Document /></el-icon> {{ file.name }}
                      </el-link>
                    </div>
                  </el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 技术详情对话框 -->
            <el-dialog v-model="showTechnologyDialog" title="技术共享详情" width="800px">
              <div v-if="selectedTechnology" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="技术标题">{{ selectedTechnology.title }}</el-descriptions-item>
                  <el-descriptions-item label="技术领域">{{ selectedTechnology.field }}</el-descriptions-item>
                  <el-descriptions-item label="技术成熟度">{{ selectedTechnology.maturity }}</el-descriptions-item>
                  <el-descriptions-item label="应用场景">{{ selectedTechnology.application }}</el-descriptions-item>
                  <el-descriptions-item label="咨询费用">{{ selectedTechnology.consultationFee }}</el-descriptions-item>
                  <el-descriptions-item label="技术简介">{{ selectedTechnology.description }}</el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedTechnology.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedTechnology.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedTechnology.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedTechnology.createTime) }}</el-descriptions-item>
                  <el-descriptions-item label="附件" v-if="selectedTechnology.attachments && selectedTechnology.attachments.length">
                    <div class="attachments">
                      <el-link type="primary" v-for="file in selectedTechnology.attachments" :key="file.name" :href="file.url">
                        <el-icon><Document /></el-icon> {{ file.name }}
                      </el-link>
                    </div>
                  </el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>
          </el-tabs>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Management, HomeFilled, ShoppingCart, Link, 
  Tools, Van, Money, User, Setting, Switch, ArrowDown,
  Document
} from '@element-plus/icons-vue'

const router = useRouter()
const activeMenu = ref('manufacturing')
const activeTab = ref('equipment-audit')
const pendingEquipment = ref<any[]>([])
const pendingCapacity = ref<any[]>([])
const pendingTechnology = ref<any[]>([])
const publishedEquipment = ref<any[]>([])
const publishedCapacity = ref<any[]>([])
const publishedTechnology = ref<any[]>([])
const contactRecords = ref<any[]>([])
let refreshInterval: number | null = null

// 详情对话框控制
const showEquipmentDialog = ref(false)
const showCapacityDialog = ref(false)
const showTechnologyDialog = ref(false)

// 选中的项目
const selectedEquipment = ref<any>(null)
const selectedCapacity = ref<any>(null)
const selectedTechnology = ref<any>(null)

const pageTitle = computed(() => {
  const titles: Record<string, string> = {
    dashboard: '首页',
    collective: '集采集销管理',
    trading: '撮合交易管理',
    manufacturing: '共享制造管理',
    logistics: '物流仓储管理',
    finance: '金融服务管理',
    users: '用户管理',
    settings: '系统设置'
  }
  return titles[activeMenu.value] || '共享制造管理'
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
  } else if (key === 'dashboard') {
    router.push('/admin/dashboard')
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

const loadPendingData = () => {
  const pendingEquipmentData = localStorage.getItem('pendingEquipment')
  if (pendingEquipmentData) {
    pendingEquipment.value = JSON.parse(pendingEquipmentData)
  }
  
  const pendingCapacityData = localStorage.getItem('pendingCapacity')
  if (pendingCapacityData) {
    pendingCapacity.value = JSON.parse(pendingCapacityData)
  }
  
  const pendingTechnologyData = localStorage.getItem('pendingTechnology')
  if (pendingTechnologyData) {
    pendingTechnology.value = JSON.parse(pendingTechnologyData)
  }
  
  // 检查是否有新的待审核项目
  // 已移除通知，改为在标签页显示数字提示
}

const loadPublishedData = () => {
  const equipmentData = localStorage.getItem('equipmentList')
  if (equipmentData) {
    publishedEquipment.value = JSON.parse(equipmentData)
  }
  
  const capacityData = localStorage.getItem('capacityList')
  if (capacityData) {
    publishedCapacity.value = JSON.parse(capacityData)
  }
  
  const technologyData = localStorage.getItem('technologyList')
  if (technologyData) {
    publishedTechnology.value = JSON.parse(technologyData)
  }
}

const loadContactRecords = () => {
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactRecords.value = contacts.filter((item: any) => 
      ['equipment', 'capacity', 'technology'].includes(item.type)
    )
  }
}

const approveEquipment = (id: number) => {
  const pendingEquipmentData = localStorage.getItem('pendingEquipment')
  if (pendingEquipmentData) {
    const pendingEquipmentList = JSON.parse(pendingEquipmentData)
    const index = pendingEquipmentList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const approvedEquipment = pendingEquipmentList[index]
      const updatedPendingEquipment = pendingEquipmentList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingEquipment', JSON.stringify(updatedPendingEquipment))
      const equipmentData = localStorage.getItem('equipmentList')
      const equipmentList = equipmentData ? JSON.parse(equipmentData) : []
      equipmentList.push({
        ...approvedEquipment,
        status: '已发布',
        available: 'available'
      })
      localStorage.setItem('equipmentList', JSON.stringify(equipmentList))
      ElMessage.success('设备共享已发布')
      loadPendingData()
      loadPublishedData()
    }
  }
}

const rejectEquipment = (id: number) => {
  const pendingEquipmentData = localStorage.getItem('pendingEquipment')
  if (pendingEquipmentData) {
    const pendingEquipmentList = JSON.parse(pendingEquipmentData)
    const updatedPendingEquipment = pendingEquipmentList.filter((item: any) => item.id !== id)
    localStorage.setItem('pendingEquipment', JSON.stringify(updatedPendingEquipment))
    ElMessage.success('设备共享已拒绝')
    loadPendingData()
  }
}

const approveCapacity = (id: number) => {
  const pendingCapacityData = localStorage.getItem('pendingCapacity')
  if (pendingCapacityData) {
    const pendingCapacityList = JSON.parse(pendingCapacityData)
    const index = pendingCapacityList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const approvedCapacity = pendingCapacityList[index]
      const updatedPendingCapacity = pendingCapacityList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingCapacity', JSON.stringify(updatedPendingCapacity))
      const capacityData = localStorage.getItem('capacityList')
      const capacityList = capacityData ? JSON.parse(capacityData) : []
      capacityList.push({
        ...approvedCapacity,
        status: '已发布',
        available: 'available'
      })
      localStorage.setItem('capacityList', JSON.stringify(capacityList))
      ElMessage.success('产能共享已发布')
      loadPendingData()
      loadPublishedData()
    }
  }
}

const rejectCapacity = (id: number) => {
  const pendingCapacityData = localStorage.getItem('pendingCapacity')
  if (pendingCapacityData) {
    const pendingCapacityList = JSON.parse(pendingCapacityData)
    const updatedPendingCapacity = pendingCapacityList.filter((item: any) => item.id !== id)
    localStorage.setItem('pendingCapacity', JSON.stringify(updatedPendingCapacity))
    ElMessage.success('产能共享已拒绝')
    loadPendingData()
  }
}

const approveTechnology = (id: number) => {
  const pendingTechnologyData = localStorage.getItem('pendingTechnology')
  if (pendingTechnologyData) {
    const pendingTechnologyList = JSON.parse(pendingTechnologyData)
    const index = pendingTechnologyList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const approvedTechnology = pendingTechnologyList[index]
      const updatedPendingTechnology = pendingTechnologyList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingTechnology', JSON.stringify(updatedPendingTechnology))
      const technologyData = localStorage.getItem('technologyList')
      const technologyList = technologyData ? JSON.parse(technologyData) : []
      technologyList.push({
        ...approvedTechnology,
        status: '已发布',
        available: 'available'
      })
      localStorage.setItem('technologyList', JSON.stringify(technologyList))
      ElMessage.success('技术共享已发布')
      loadPendingData()
      loadPublishedData()
    }
  }
}

const rejectTechnology = (id: number) => {
  const pendingTechnologyData = localStorage.getItem('pendingTechnology')
  if (pendingTechnologyData) {
    const pendingTechnologyList = JSON.parse(pendingTechnologyData)
    const updatedPendingTechnology = pendingTechnologyList.filter((item: any) => item.id !== id)
    localStorage.setItem('pendingTechnology', JSON.stringify(updatedPendingTechnology))
    ElMessage.success('技术共享已拒绝')
    loadPendingData()
  }
}

const removePublishedEquipment = (id: number) => {
  const equipmentData = localStorage.getItem('equipmentList')
  if (equipmentData) {
    const equipmentList = JSON.parse(equipmentData)
    const index = equipmentList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedEquipment = equipmentList[index]
      const updatedEquipmentList = equipmentList.filter((item: any) => item.id !== id)
      localStorage.setItem('equipmentList', JSON.stringify(updatedEquipmentList))
      const removedEquipmentData = localStorage.getItem('removedEquipmentList')
      const removedEquipmentList = removedEquipmentData ? JSON.parse(removedEquipmentData) : []
      removedEquipmentList.push(removedEquipment)
      localStorage.setItem('removedEquipmentList', JSON.stringify(removedEquipmentList))
      ElMessage.success('设备共享已下架')
      loadPublishedData()
    }
  }
}

const removePublishedCapacity = (id: number) => {
  const capacityData = localStorage.getItem('capacityList')
  if (capacityData) {
    const capacityList = JSON.parse(capacityData)
    const index = capacityList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedCapacity = capacityList[index]
      const updatedCapacityList = capacityList.filter((item: any) => item.id !== id)
      localStorage.setItem('capacityList', JSON.stringify(updatedCapacityList))
      const removedCapacityData = localStorage.getItem('removedCapacityList')
      const removedCapacityList = removedCapacityData ? JSON.parse(removedCapacityData) : []
      removedCapacityList.push(removedCapacity)
      localStorage.setItem('removedCapacityList', JSON.stringify(removedCapacityList))
      ElMessage.success('产能共享已下架')
      loadPublishedData()
    }
  }
}

const removePublishedTechnology = (id: number) => {
  const technologyData = localStorage.getItem('technologyList')
  if (technologyData) {
    const technologyList = JSON.parse(technologyData)
    const index = technologyList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedTechnology = technologyList[index]
      const updatedTechnologyList = technologyList.filter((item: any) => item.id !== id)
      localStorage.setItem('technologyList', JSON.stringify(updatedTechnologyList))
      const removedTechnologyData = localStorage.getItem('removedTechnologyList')
      const removedTechnologyList = removedTechnologyData ? JSON.parse(removedTechnologyData) : []
      removedTechnologyList.push(removedTechnology)
      localStorage.setItem('removedTechnologyList', JSON.stringify(removedTechnologyList))
      ElMessage.success('技术共享已下架')
      loadPublishedData()
    }
  }
}

const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`
}

const getTypeLabel = (type: string) => {
  const typeMap: Record<string, string> = {
    'equipment': '设备共享',
    'capacity': '产能共享',
    'technology': '技术共享'
  }
  return typeMap[type] || type
}

// 查看设备详情
const viewEquipmentDetails = (equipment: any) => {
  selectedEquipment.value = equipment
  showEquipmentDialog.value = true
}

// 查看产能详情
const viewCapacityDetails = (capacity: any) => {
  selectedCapacity.value = capacity
  showCapacityDialog.value = true
}

// 查看技术详情
const viewTechnologyDetails = (technology: any) => {
  selectedTechnology.value = technology
  showTechnologyDialog.value = true
}

onMounted(() => {
  loadPendingData()
  loadPublishedData()
  loadContactRecords()
  refreshInterval = window.setInterval(() => {
    loadPendingData()
    loadPublishedData()
    loadContactRecords()
  }, 5000)
})

onUnmounted(() => {
  if (refreshInterval) {
    clearInterval(refreshInterval)
  }
})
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

.header-right {
  display: flex;
  align-items: center;
  gap: 20px;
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

.manufacturing-management {
  padding: 0;
}

.manufacturing-management h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 20px;
}

.detail-content {
  max-height: 600px;
  overflow-y: auto;
}

.description {
  line-height: 1.6;
  white-space: pre-wrap;
}

.attachments {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.attachments .el-link {
  margin-right: 20px;
}
</style>
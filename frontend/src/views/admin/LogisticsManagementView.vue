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
        <div class="logistics-management">
          <h3>物流仓储管理</h3>
          <el-tabs v-model="activeTab" type="border-card">
            <el-tab-pane :label="`物流服务审核 ${pendingLogistics.length > 0 ? `(${pendingLogistics.length})` : ''}`" name="logistics-audit">
              <el-table :data="pendingLogistics" style="width: 100%">
                <el-table-column prop="companyName" label="物流公司" />
                <el-table-column prop="route" label="运输路线" width="180" />
                <el-table-column prop="vehicleType" label="车型" width="120" />
                <el-table-column prop="price" label="报价" width="100" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewLogisticsDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveLogistics(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectLogistics(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane :label="`仓储服务审核 ${pendingWarehouse.length > 0 ? `(${pendingWarehouse.length})` : ''}`" name="warehouse-audit">
              <el-table :data="pendingWarehouse" style="width: 100%">
                <el-table-column prop="companyName" label="仓储公司" />
                <el-table-column prop="location" label="仓库地址" width="180" />
                <el-table-column prop="area" label="面积" width="100" />
                <el-table-column prop="rent" label="租金" width="130" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewWarehouseDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveWarehouse(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectWarehouse(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane :label="`物流需求审核 ${pendingDemand.length > 0 ? `(${pendingDemand.length})` : ''}`" name="demand-audit">
              <el-table :data="pendingDemand" style="width: 100%">
                <el-table-column prop="companyName" label="需求公司" />
                <el-table-column prop="goodsType" label="货物类型" width="120" />
                <el-table-column prop="loadingPlace" label="装货地" width="150" />
                <el-table-column prop="unloadingPlace" label="卸货地" width="150" />
                <el-table-column prop="expectedFreight" label="期望运费" width="100" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="120" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewDemandDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveDemand(scope.row.id)">同意</el-button>
                    <el-button type="danger" size="small" @click="rejectDemand(scope.row.id)">拒绝</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布物流服务" name="published-logistics">
              <el-table :data="publishedLogistics" style="width: 100%">
                <el-table-column prop="companyName" label="物流公司" />
                <el-table-column prop="route" label="运输路线" width="180" />
                <el-table-column prop="vehicleType" label="车型" width="120" />
                <el-table-column prop="price" label="报价" width="100" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewLogisticsDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removeLogistics(scope.row.id)">下架</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布仓储服务" name="published-warehouse">
              <el-table :data="publishedWarehouse" style="width: 100%">
                <el-table-column prop="companyName" label="仓储公司" />
                <el-table-column prop="location" label="仓库地址" width="180" />
                <el-table-column prop="area" label="面积" width="100" />
                <el-table-column prop="rent" label="租金" width="130" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewWarehouseDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removeWarehouse(scope.row.id)">下架</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <el-tab-pane label="已发布物流需求" name="published-demand">
              <el-table :data="publishedDemand" style="width: 100%">
                <el-table-column prop="companyName" label="需求公司" />
                <el-table-column prop="goodsType" label="货物类型" width="120" />
                <el-table-column prop="loadingPlace" label="装货地" width="150" />
                <el-table-column prop="unloadingPlace" label="卸货地" width="150" />
                <el-table-column prop="expectedFreight" label="期望运费" width="100" />
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewDemandDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removeDemand(scope.row.id)">下架</el-button>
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

            <!-- 物流服务详情对话框 -->
            <el-dialog v-model="showLogisticsDialog" title="物流服务详情" width="800px">
              <div v-if="selectedLogistics" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="线路">{{ selectedLogistics.route }}</el-descriptions-item>
                  <el-descriptions-item label="车型">{{ selectedLogistics.vehicleType }}</el-descriptions-item>
                  <el-descriptions-item label="载重">{{ selectedLogistics.loadCapacity }}</el-descriptions-item>
                  <el-descriptions-item label="可发车时间">{{ formatDate(selectedLogistics.dispatchTime) }}</el-descriptions-item>
                  <el-descriptions-item label="报价">{{ selectedLogistics.price }}</el-descriptions-item>
                  <el-descriptions-item label="详情" v-if="selectedLogistics.description">
                    <div class="description">{{ selectedLogistics.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedLogistics.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedLogistics.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedLogistics.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedLogistics.createTime) }}</el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 仓储服务详情对话框 -->
            <el-dialog v-model="showWarehouseDialog" title="仓储服务详情" width="800px">
              <div v-if="selectedWarehouse" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="仓库位置">{{ selectedWarehouse.location }}</el-descriptions-item>
                  <el-descriptions-item label="面积">{{ selectedWarehouse.area }}</el-descriptions-item>
                  <el-descriptions-item label="租金">{{ selectedWarehouse.rent }}</el-descriptions-item>
                  <el-descriptions-item label="配套设施">{{ selectedWarehouse.facilities }}</el-descriptions-item>
                  <el-descriptions-item label="详情" v-if="selectedWarehouse.description">
                    <div class="description">{{ selectedWarehouse.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedWarehouse.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedWarehouse.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedWarehouse.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedWarehouse.createTime) }}</el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 物流需求详情对话框 -->
            <el-dialog v-model="showDemandDialog" title="物流需求详情" width="800px">
              <div v-if="selectedDemand" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="货物类型">{{ selectedDemand.goodsType }}</el-descriptions-item>
                  <el-descriptions-item label="重量/体积">{{ selectedDemand.weightVolume }}</el-descriptions-item>
                  <el-descriptions-item label="装货地">{{ selectedDemand.loadingPlace }}</el-descriptions-item>
                  <el-descriptions-item label="卸货地">{{ selectedDemand.unloadingPlace }}</el-descriptions-item>
                  <el-descriptions-item label="期望运费">{{ selectedDemand.expectedFreight }}</el-descriptions-item>
                  <el-descriptions-item label="紧急">{{ selectedDemand.urgent ? '是' : '否' }}</el-descriptions-item>
                  <el-descriptions-item label="特殊要求">{{ selectedDemand.specialRequirements }}</el-descriptions-item>
                  <el-descriptions-item label="详情" v-if="selectedDemand.description">
                    <div class="description">{{ selectedDemand.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedDemand.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedDemand.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedDemand.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedDemand.createTime) }}</el-descriptions-item>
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
const activeMenu = ref('logistics')
const activeTab = ref('logistics-audit')
const pendingLogistics = ref<any[]>([])
const pendingWarehouse = ref<any[]>([])
const pendingDemand = ref<any[]>([])
const publishedLogistics = ref<any[]>([])
const publishedWarehouse = ref<any[]>([])
const publishedDemand = ref<any[]>([])
const contactRecords = ref<any[]>([])
let refreshInterval: number | null = null

// 详情对话框控制
const showLogisticsDialog = ref(false)
const showWarehouseDialog = ref(false)
const showDemandDialog = ref(false)

// 选中的项目
const selectedLogistics = ref<any>(null)
const selectedWarehouse = ref<any>(null)
const selectedDemand = ref<any>(null)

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
  return titles[activeMenu.value] || '物流仓储管理'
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
  // 清空现有数据
  pendingLogistics.value = []
  pendingWarehouse.value = []
  pendingDemand.value = []
  
  const pendingLogisticsData = localStorage.getItem('pendingLogistics')
  if (pendingLogisticsData) {
    try {
      const parsedData = JSON.parse(pendingLogisticsData)
      pendingLogistics.value = parsedData.map((item: any) => ({
        ...item,
        companyName: item.companyName || '未知公司'
      }))
    } catch (error) {
      console.error('解析 pendingLogistics 数据失败:', error)
      localStorage.removeItem('pendingLogistics')
    }
  }
  
  const pendingWarehouseData = localStorage.getItem('pendingWarehouse')
  if (pendingWarehouseData) {
    try {
      const parsedData = JSON.parse(pendingWarehouseData)
      pendingWarehouse.value = parsedData.map((item: any) => ({
        ...item,
        companyName: item.companyName || '未知公司'
      }))
    } catch (error) {
      console.error('解析 pendingWarehouse 数据失败:', error)
      localStorage.removeItem('pendingWarehouse')
    }
  }
  
  const pendingDemandData = localStorage.getItem('pendingDemand')
  if (pendingDemandData) {
    try {
      const parsedData = JSON.parse(pendingDemandData)
      pendingDemand.value = parsedData.map((item: any) => ({
        ...item,
        companyName: item.companyName || '未知公司'
      }))
    } catch (error) {
      console.error('解析 pendingDemand 数据失败:', error)
      localStorage.removeItem('pendingDemand')
    }
  }
  
  // 检查是否有新的待审核项目
  // 已移除通知，改为在标签页显示数字提示
}

const loadPublishedData = () => {
  const logisticsData = localStorage.getItem('logisticsList')
  if (logisticsData) {
    publishedLogistics.value = JSON.parse(logisticsData).map((item: any) => ({
      ...item,
      companyName: item.companyName || '未知公司'
    }))
  }
  
  const warehouseData = localStorage.getItem('warehouseList')
  if (warehouseData) {
    publishedWarehouse.value = JSON.parse(warehouseData).map((item: any) => ({
      ...item,
      companyName: item.companyName || '未知公司'
    }))
  }
  
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    publishedDemand.value = JSON.parse(demandData).map((item: any) => ({
      ...item,
      companyName: item.companyName || '未知公司'
    }))
  }
}

const loadContactRecords = () => {
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactRecords.value = contacts.filter((item: any) => 
      ['logistics', 'warehouse'].includes(item.type)
    )
  }
}

const approveLogistics = (id: number) => {
  try {
    console.log('开始审核物流服务，ID:', id)
    
    // 先获取当前localStorage数据
    const pendingLogisticsData = localStorage.getItem('pendingLogistics')
    console.log('当前pendingLogistics数据:', pendingLogisticsData)
    
    if (pendingLogisticsData) {
      const pendingLogisticsList = JSON.parse(pendingLogisticsData)
      console.log('解析后pendingLogisticsList:', pendingLogisticsList)
      
      const index = pendingLogisticsList.findIndex((item: any) => item.id === id)
      console.log('找到的索引:', index)
      
      if (index !== -1) {
        const approvedLogistics = pendingLogisticsList[index]
        console.log('要审核的物流服务:', approvedLogistics)
        
        const updatedPendingLogistics = pendingLogisticsList.filter((item: any) => item.id !== id)
        console.log('更新后的pendingLogisticsList:', updatedPendingLogistics)
        
        // 保存更新后的数据
        localStorage.setItem('pendingLogistics', JSON.stringify(updatedPendingLogistics))
        console.log('保存到localStorage成功')
        
        // 验证保存是否成功
        const savedPendingData = localStorage.getItem('pendingLogistics')
        console.log('保存后读取的数据:', savedPendingData)
        
        const logisticsData = localStorage.getItem('logisticsList')
        const logisticsList = logisticsData ? JSON.parse(logisticsData) : []
        console.log('当前logisticsList:', logisticsList)
        
        logisticsList.push({
          ...approvedLogistics,
          status: '已发布',
          available: 'available'
        })
        console.log('更新后的logisticsList:', logisticsList)
        
        localStorage.setItem('logisticsList', JSON.stringify(logisticsList))
        console.log('保存logisticsList成功')
        
        ElMessage.success('物流服务已发布')
        loadPendingData()
        loadPublishedData()
      } else {
        ElMessage.error('未找到该物流服务')
      }
    } else {
      ElMessage.error('暂无待审核的物流服务')
    }
  } catch (error) {
    console.error('审核物流服务失败:', error)
    ElMessage.error('审核失败，请刷新页面重试')
  }
}

const rejectLogistics = (id: number) => {
  try {
    const pendingLogisticsData = localStorage.getItem('pendingLogistics')
    if (pendingLogisticsData) {
      const pendingLogisticsList = JSON.parse(pendingLogisticsData)
      const updatedPendingLogistics = pendingLogisticsList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingLogistics', JSON.stringify(updatedPendingLogistics))
      ElMessage.success('物流服务已拒绝')
      loadPendingData()
    } else {
      ElMessage.error('暂无待审核的物流服务')
    }
  } catch (error) {
    console.error('拒绝物流服务失败:', error)
    ElMessage.error('操作失败，请刷新页面重试')
  }
}

const approveWarehouse = (id: number) => {
  try {
    const pendingWarehouseData = localStorage.getItem('pendingWarehouse')
    if (pendingWarehouseData) {
      const pendingWarehouseList = JSON.parse(pendingWarehouseData)
      const index = pendingWarehouseList.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        const approvedWarehouse = pendingWarehouseList[index]
        const updatedPendingWarehouse = pendingWarehouseList.filter((item: any) => item.id !== id)
        localStorage.setItem('pendingWarehouse', JSON.stringify(updatedPendingWarehouse))
        
        const warehouseData = localStorage.getItem('warehouseList')
        const warehouseList = warehouseData ? JSON.parse(warehouseData) : []
        warehouseList.push({
          ...approvedWarehouse,
          status: '已发布',
          available: 'available'
        })
        localStorage.setItem('warehouseList', JSON.stringify(warehouseList))
        
        ElMessage.success('仓储服务已发布')
        loadPendingData()
        loadPublishedData()
      } else {
        ElMessage.error('未找到该仓储服务')
      }
    } else {
      ElMessage.error('暂无待审核的仓储服务')
    }
  } catch (error) {
    console.error('审核仓储服务失败:', error)
    ElMessage.error('审核失败，请刷新页面重试')
  }
}

const rejectWarehouse = (id: number) => {
  try {
    const pendingWarehouseData = localStorage.getItem('pendingWarehouse')
    if (pendingWarehouseData) {
      const pendingWarehouseList = JSON.parse(pendingWarehouseData)
      const updatedPendingWarehouse = pendingWarehouseList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingWarehouse', JSON.stringify(updatedPendingWarehouse))
      ElMessage.success('仓储服务已拒绝')
      loadPendingData()
    } else {
      ElMessage.error('暂无待审核的仓储服务')
    }
  } catch (error) {
    console.error('拒绝仓储服务失败:', error)
    ElMessage.error('操作失败，请刷新页面重试')
  }
}

const removeLogistics = (id: number) => {
  const logisticsData = localStorage.getItem('logisticsList')
  if (logisticsData) {
    const logisticsList = JSON.parse(logisticsData)
    const index = logisticsList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedLogistics = logisticsList[index]
      const updatedLogisticsList = logisticsList.filter((item: any) => item.id !== id)
      localStorage.setItem('logisticsList', JSON.stringify(updatedLogisticsList))
      const removedLogisticsData = localStorage.getItem('removedLogisticsList')
      const removedLogisticsList = removedLogisticsData ? JSON.parse(removedLogisticsData) : []
      removedLogisticsList.push(removedLogistics)
      localStorage.setItem('removedLogisticsList', JSON.stringify(removedLogisticsList))
      ElMessage.success('物流服务已下架')
      loadPublishedData()
    }
  }
}

const removeWarehouse = (id: number) => {
  const warehouseData = localStorage.getItem('warehouseList')
  if (warehouseData) {
    const warehouseList = JSON.parse(warehouseData)
    const index = warehouseList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedWarehouse = warehouseList[index]
      const updatedWarehouseList = warehouseList.filter((item: any) => item.id !== id)
      localStorage.setItem('warehouseList', JSON.stringify(updatedWarehouseList))
      const removedWarehouseData = localStorage.getItem('removedWarehouseList')
      const removedWarehouseList = removedWarehouseData ? JSON.parse(removedWarehouseData) : []
      removedWarehouseList.push(removedWarehouse)
      localStorage.setItem('removedWarehouseList', JSON.stringify(removedWarehouseList))
      ElMessage.success('仓储服务已下架')
      loadPublishedData()
    }
  }
}

const approveDemand = (id: number) => {
  try {
    const pendingDemandData = localStorage.getItem('pendingDemand')
    if (pendingDemandData) {
      const pendingDemandList = JSON.parse(pendingDemandData)
      const index = pendingDemandList.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        const approvedDemand = pendingDemandList[index]
        const updatedPendingDemand = pendingDemandList.filter((item: any) => item.id !== id)
        localStorage.setItem('pendingDemand', JSON.stringify(updatedPendingDemand))
        
        const demandData = localStorage.getItem('demandList')
        const demandList = demandData ? JSON.parse(demandData) : []
        demandList.push({
          ...approvedDemand,
          status: '已发布',
          urgent: approvedDemand.urgent
        })
        localStorage.setItem('demandList', JSON.stringify(demandList))
        
        ElMessage.success('物流需求已发布')
        loadPendingData()
        loadPublishedData()
      } else {
        ElMessage.error('未找到该物流需求')
      }
    } else {
      ElMessage.error('暂无待审核的物流需求')
    }
  } catch (error) {
    console.error('审核物流需求失败:', error)
    ElMessage.error('审核失败，请刷新页面重试')
  }
}

const rejectDemand = (id: number) => {
  try {
    const pendingDemandData = localStorage.getItem('pendingDemand')
    if (pendingDemandData) {
      const pendingDemandList = JSON.parse(pendingDemandData)
      const updatedPendingDemand = pendingDemandList.filter((item: any) => item.id !== id)
      localStorage.setItem('pendingDemand', JSON.stringify(updatedPendingDemand))
      ElMessage.success('物流需求已拒绝')
      loadPendingData()
    } else {
      ElMessage.error('暂无待审核的物流需求')
    }
  } catch (error) {
    console.error('拒绝物流需求失败:', error)
    ElMessage.error('操作失败，请刷新页面重试')
  }
}

const removeDemand = (id: number) => {
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    const demandList = JSON.parse(demandData)
    const index = demandList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      const removedDemand = demandList[index]
      const updatedDemandList = demandList.filter((item: any) => item.id !== id)
      localStorage.setItem('demandList', JSON.stringify(updatedDemandList))
      const removedDemandData = localStorage.getItem('removedDemandList')
      const removedDemandList = removedDemandData ? JSON.parse(removedDemandData) : []
      removedDemandList.push(removedDemand)
      localStorage.setItem('removedDemandList', JSON.stringify(removedDemandList))
      ElMessage.success('物流需求已下架')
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
    'logistics': '物流服务',
    'warehouse': '仓储服务'
  }
  return typeMap[type] || type
}

// 查看物流服务详情
const viewLogisticsDetails = (logistics: any) => {
  selectedLogistics.value = logistics
  showLogisticsDialog.value = true
}

// 查看仓储服务详情
const viewWarehouseDetails = (warehouse: any) => {
  selectedWarehouse.value = warehouse
  showWarehouseDialog.value = true
}

// 查看物流需求详情
const viewDemandDetails = (demand: any) => {
  selectedDemand.value = demand
  showDemandDialog.value = true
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

.logistics-management {
  padding: 0;
}

.logistics-management h3 {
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

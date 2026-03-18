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
        <div class="trading-management">
          <h3>撮合交易管理</h3>
          
          <el-tabs v-model="activeTab" type="border-card">
            <!-- 供应信息审核 -->
            <el-tab-pane :label="`供应信息审核 ${pendingSupplies.length > 0 ? `(${pendingSupplies.length})` : ''}`" name="supply">
              <el-table :data="pendingSupplies" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="name" label="商品名称" />
                <el-table-column label="商品分类" width="120">
                  <template #default="scope">
                    {{ getCategoryLabel(scope.row.category) }}
                  </template>
                </el-table-column>
                <el-table-column label="商品状态" width="100">
                  <template #default="scope">
                    {{ getProductStatusLabel(scope.row.productStatus) }}
                  </template>
                </el-table-column>
                <el-table-column prop="spec" label="规格" width="120" />
                <el-table-column prop="price" label="价格" width="100" />
                <el-table-column prop="stock" label="库存" width="80" />
                <el-table-column prop="deliveryLocation" label="交货地" width="150" />
                <el-table-column prop="paymentMethod" label="付款方式" width="150" />
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="approveSupply(scope.row.id)">
                      同意
                    </el-button>
                    <el-button type="danger" size="small" @click="rejectSupply(scope.row.id)">
                      拒绝
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
            <!-- 已发布供应信息 -->
            <el-tab-pane label="已发布供应信息" name="published-supply">
              <el-table :data="publishedSupplies" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="name" label="商品名称" />
                <el-table-column label="商品分类" width="120">
                  <template #default="scope">
                    {{ getCategoryLabel(scope.row.category) }}
                  </template>
                </el-table-column>
                <el-table-column label="商品状态" width="100">
                  <template #default="scope">
                    {{ getProductStatusLabel(scope.row.productStatus) }}
                  </template>
                </el-table-column>
                <el-table-column prop="spec" label="规格" width="120" />
                <el-table-column prop="price" label="价格" width="100" />
                <el-table-column prop="stock" label="库存" width="80" />
                <el-table-column prop="deliveryLocation" label="交货地" width="150" />
                <el-table-column prop="paymentMethod" label="付款方式" width="150" />
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewSupplyContactInfo(scope.row.id, scope.row.name)">
                      查看洽谈
                    </el-button>
                    <el-button type="danger" size="small" @click="removeSupply(scope.row.id)">
                      下架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
            
            <!-- 已下架供应信息 -->
            <el-tab-pane label="已下架供应信息" name="removed-supply">
              <el-table :data="removedSupplies" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="name" label="商品名称" />
                <el-table-column label="商品分类" width="120">
                  <template #default="scope">
                    {{ getCategoryLabel(scope.row.category) }}
                  </template>
                </el-table-column>
                <el-table-column label="商品状态" width="100">
                  <template #default="scope">
                    {{ getProductStatusLabel(scope.row.productStatus) }}
                  </template>
                </el-table-column>
                <el-table-column prop="spec" label="规格" width="120" />
                <el-table-column prop="price" label="价格" width="100" />
                <el-table-column prop="stock" label="库存" width="80" />
                <el-table-column prop="deliveryLocation" label="交货地" width="150" />
                <el-table-column prop="paymentMethod" label="付款方式" width="150" />
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="详情" width="100">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewDetails(scope.row)">
                      查看
                    </el-button>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150" fixed="right">
                  <template #default="scope">
                    <el-button type="info" size="small" @click="viewSupplyContactInfo(scope.row.id, scope.row.name)">
                      查看洽谈
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreSupply(scope.row)">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 供应信息详情对话框 -->
            <el-dialog v-model="showDetailDialog" title="供应信息详情" width="800px">
              <div v-if="selectedSupply" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="商品名称">{{ selectedSupply.name }}</el-descriptions-item>
                  <el-descriptions-item label="商品分类">{{ getCategoryLabel(selectedSupply.category) }}</el-descriptions-item>
                  <el-descriptions-item label="商品状态">{{ getProductStatusLabel(selectedSupply.productStatus) }}</el-descriptions-item>
                  <el-descriptions-item label="规格">{{ selectedSupply.spec }}</el-descriptions-item>
                  <el-descriptions-item label="价格">{{ selectedSupply.price }} 元</el-descriptions-item>
                  <el-descriptions-item label="库存">{{ selectedSupply.stock }}</el-descriptions-item>
                  <el-descriptions-item label="交货地">{{ selectedSupply.deliveryLocation }}</el-descriptions-item>
                  <el-descriptions-item label="付款方式">{{ selectedSupply.paymentMethod }}</el-descriptions-item>
                  <el-descriptions-item label="详情公告" v-if="selectedSupply.description">
                    <div class="description">{{ selectedSupply.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedSupply.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedSupply.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedSupply.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedSupply.createTime) }}</el-descriptions-item>
                  <el-descriptions-item label="附件" v-if="selectedSupply.attachments && selectedSupply.attachments.length">
                    <div class="attachments">
                      <el-link type="primary" v-for="file in selectedSupply.attachments" :key="file.name" :href="file.url">
                        <el-icon><Document /></el-icon> {{ file.name }}
                      </el-link>
                    </div>
                  </el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 采购需求详情对话框 -->
            <el-dialog v-model="showDemandDetailDialog" title="采购需求详情" width="800px">
              <div v-if="selectedDemand" class="detail-content">
                <el-descriptions :column="1" border>
                  <el-descriptions-item label="商品需求">{{ selectedDemand.productName }}</el-descriptions-item>
                  <el-descriptions-item label="规格要求">
                    <div class="description">{{ selectedDemand.specRequirement }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="采购量">{{ selectedDemand.quantity }}</el-descriptions-item>
                  <el-descriptions-item label="期望价格">{{ selectedDemand.expectedPrice }} 元</el-descriptions-item>
                  <el-descriptions-item label="交货时间">{{ formatDate(selectedDemand.deliveryTime) }}</el-descriptions-item>
                  <el-descriptions-item label="紧急">{{ selectedDemand.urgent ? '是' : '否' }}</el-descriptions-item>
                  <el-descriptions-item label="详情公告" v-if="selectedDemand.description">
                    <div class="description">{{ selectedDemand.description }}</div>
                  </el-descriptions-item>
                  <el-descriptions-item label="联系人">{{ selectedDemand.contactName }}</el-descriptions-item>
                  <el-descriptions-item label="联系电话">{{ selectedDemand.contactPhone }}</el-descriptions-item>
                  <el-descriptions-item label="公司名称">{{ selectedDemand.companyName }}</el-descriptions-item>
                  <el-descriptions-item label="提交时间">{{ formatDate(selectedDemand.publishTime) }}</el-descriptions-item>
                  <el-descriptions-item label="附件" v-if="selectedDemand.attachments && selectedDemand.attachments.length">
                    <div class="attachments">
                      <el-link type="primary" v-for="file in selectedDemand.attachments" :key="file.name" :href="file.url">
                        <el-icon><Document /></el-icon> {{ file.name }}
                      </el-link>
                    </div>
                  </el-descriptions-item>
                </el-descriptions>
              </div>
            </el-dialog>

            <!-- 洽谈信息对话框 -->
            <el-dialog v-model="showContactInfoDialog" :title="`${currentActivityTitle} - 洽谈信息`" width="800px">
              <el-table :data="contactInfoList" style="width: 100%">
                <el-table-column prop="userId" label="公司名称" width="150" />
                <el-table-column prop="contactName" label="联系人" width="100" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="contactDate" label="洽谈时间" width="200">
                  <template #default="scope">
                    {{ formatDate(scope.row.contactDate) }}
                  </template>
                </el-table-column>
              </el-table>
            </el-dialog>

            <!-- 已发布采购需求 -->
            <el-tab-pane label="已发布采购需求" name="published-demand">
              <el-table :data="publishedDemands" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="productName" label="商品需求" />
                <el-table-column prop="specRequirement" label="规格要求" width="150" />
                <el-table-column prop="quantity" label="采购量" width="100" />
                <el-table-column prop="expectedPrice" label="期望价格" width="120" />
                <el-table-column prop="deliveryTime" label="交货时间" width="120">
                  <template #default="scope">
                    {{ formatDate(scope.row.deliveryTime) }}
                  </template>
                </el-table-column>
                <el-table-column prop="urgent" label="紧急" width="80">
                  <template #default="scope">
                    <el-tag type="danger" v-if="scope.row.urgent">是</el-tag>
                    <el-tag v-else>否</el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="publishTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.publishTime) }}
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
                    <el-button type="info" size="small" @click="viewDemandContactInfo(scope.row.id, scope.row.productName)">
                      查看洽谈
                    </el-button>
                    <el-button type="danger" size="small" @click="removeDemand(scope.row.id)">
                      下架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
            
            <!-- 已下架采购需求 -->
            <el-tab-pane label="已下架采购需求" name="removed-demand">
              <el-table :data="removedDemands" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="productName" label="商品需求" />
                <el-table-column prop="specRequirement" label="规格要求" width="150" />
                <el-table-column prop="quantity" label="采购量" width="100" />
                <el-table-column prop="expectedPrice" label="期望价格" width="120" />
                <el-table-column prop="deliveryTime" label="交货时间" width="120">
                  <template #default="scope">
                    {{ formatDate(scope.row.deliveryTime) }}
                  </template>
                </el-table-column>
                <el-table-column prop="urgent" label="紧急" width="80">
                  <template #default="scope">
                    <el-tag type="danger" v-if="scope.row.urgent">是</el-tag>
                    <el-tag v-else>否</el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="publishTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.publishTime) }}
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
                    <el-button type="info" size="small" @click="viewDemandContactInfo(scope.row.id, scope.row.productName)">
                      查看洽谈
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreDemand(scope.row)">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 采购需求审核 -->
            <el-tab-pane :label="`采购需求审核 ${pendingDemands.length > 0 ? `(${pendingDemands.length})` : ''}`" name="demand">
              <el-table :data="pendingDemands" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="productName" label="商品需求" />
                <el-table-column prop="specRequirement" label="规格要求" width="150" />
                <el-table-column prop="quantity" label="采购量" width="100" />
                <el-table-column prop="expectedPrice" label="期望价格" width="120" />
                <el-table-column prop="deliveryTime" label="交货时间" width="120">
                  <template #default="scope">
                    {{ formatDate(scope.row.deliveryTime) }}
                  </template>
                </el-table-column>
                <el-table-column prop="urgent" label="紧急" width="80">
                  <template #default="scope">
                    <el-tag type="danger" v-if="scope.row.urgent">是</el-tag>
                    <el-tag v-else>否</el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="contactName" label="联系人" width="120" />
                <el-table-column prop="contactPhone" label="联系电话" width="150" />
                <el-table-column prop="companyName" label="公司名称" width="150" />
                <el-table-column prop="publishTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.publishTime) }}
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
                    <el-button type="primary" size="small" @click="approveDemand(scope.row.id)">
                      同意
                    </el-button>
                    <el-button type="danger" size="small" @click="rejectDemand(scope.row.id)">
                      拒绝
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
            
            <!-- 业务洽谈记录 -->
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
          </el-tabs>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Management, HomeFilled, ShoppingCart, Link, 
  Tools, Van, Money, User, Setting, Switch, ArrowDown,
  Document
} from '@element-plus/icons-vue'

const router = useRouter()
const activeMenu = ref('trading')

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
  return titles[activeMenu.value as keyof typeof titles] || '撮合交易管理'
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

// 类型定义
interface Attachment {
  name: string
  url: string
}

interface PendingSupply {
  id: number
  name: string
  category: string
  productStatus: string
  spec: string
  price: number
  stock: number
  deliveryLocation: string
  paymentMethod: string
  contactName: string
  contactPhone: string
  description: string
  companyName: string
  status: string
  createTime: string
  attachments: Attachment[]
}

interface PendingDemand {
  id: number
  productName: string
  specRequirement: string
  quantity: string
  expectedPrice: number
  deliveryTime: string
  urgent: boolean
  companyName: string
  contactName: string
  contactPhone: string
  publishTime: string
  status: string
  attachments: Attachment[]
}

const activeTab = ref('supply')
const pendingSupplies = ref<PendingSupply[]>([])
const pendingDemands = ref<PendingDemand[]>([])
const publishedSupplies = ref<PendingSupply[]>([])
const publishedDemands = ref<PendingDemand[]>([])
const removedSupplies = ref<PendingSupply[]>([])
const removedDemands = ref<PendingDemand[]>([])
const contactRecords = ref<any[]>([])
const showDetailDialog = ref(false)
const selectedSupply = ref<PendingSupply | null>(null)
const showDemandDetailDialog = ref(false)
const selectedDemand = ref<PendingDemand | null>(null)
const showContactInfoDialog = ref(false)
const currentActivityTitle = ref('')
const contactInfoList = ref<any[]>([])

// 加载待审核数据
const loadPendingData = () => {
  // 加载待审核的供应信息
  const pendingSupplyData = localStorage.getItem('pendingSupplies')
  if (pendingSupplyData) {
    pendingSupplies.value = JSON.parse(pendingSupplyData)
  }
  
  // 加载待审核的采购需求
  const pendingDemandData = localStorage.getItem('pendingDemands')
  if (pendingDemandData) {
    pendingDemands.value = JSON.parse(pendingDemandData)
  }
  
  // 加载已发布的供应信息
  const supplyData = localStorage.getItem('supplyList')
  if (supplyData) {
    publishedSupplies.value = JSON.parse(supplyData)
  }
  
  // 加载已发布的采购需求
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    publishedDemands.value = JSON.parse(demandData)
  }
  
  // 加载已下架的供应信息
  const removedSupplyData = localStorage.getItem('removedSupplyList')
  if (removedSupplyData) {
    removedSupplies.value = JSON.parse(removedSupplyData)
  }
  
  // 加载已下架的采购需求
  const removedDemandData = localStorage.getItem('removedDemandList')
  if (removedDemandData) {
    removedDemands.value = JSON.parse(removedDemandData)
  }
  
  // 加载业务洽谈记录
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactRecords.value = contacts.filter((item: any) => 
      ['supply', 'demand'].includes(item.type)
    )
  }
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`
}

// 同意供应信息
const approveSupply = (id: number) => {
  const index = pendingSupplies.value.findIndex(item => item.id === id)
  if (index !== -1) {
    const approvedSupply = pendingSupplies.value[index]
    // 将审核通过的供应信息添加到供应列表
    const supplyList = JSON.parse(localStorage.getItem('supplyList') || '[]')
    supplyList.push({
      ...approvedSupply,
      status: '上架中'
    })
    localStorage.setItem('supplyList', JSON.stringify(supplyList))
    // 从待审核列表中移除
    pendingSupplies.value.splice(index, 1)
    localStorage.setItem('pendingSupplies', JSON.stringify(pendingSupplies.value))
    ElMessage.success('供应信息审核通过')
  }
}

// 拒绝供应信息
const rejectSupply = (id: number) => {
  const index = pendingSupplies.value.findIndex(item => item.id === id)
  if (index !== -1) {
    // 从待审核列表中移除
    pendingSupplies.value.splice(index, 1)
    localStorage.setItem('pendingSupplies', JSON.stringify(pendingSupplies.value))
    ElMessage.success('供应信息审核拒绝')
  }
}

// 同意采购需求
const approveDemand = (id: number) => {
  const index = pendingDemands.value.findIndex(item => item.id === id)
  if (index !== -1) {
    const approvedDemand = pendingDemands.value[index]
    // 将审核通过的采购需求添加到需求列表
    const demandList = JSON.parse(localStorage.getItem('demandList') || '[]')
    demandList.push({
      ...approvedDemand,
      status: '已发布'
    })
    localStorage.setItem('demandList', JSON.stringify(demandList))
    // 从待审核列表中移除
    pendingDemands.value.splice(index, 1)
    localStorage.setItem('pendingDemands', JSON.stringify(pendingDemands.value))
    ElMessage.success('采购需求审核通过')
  }
}

// 拒绝采购需求
const rejectDemand = (id: number) => {
  const index = pendingDemands.value.findIndex(item => item.id === id)
  if (index !== -1) {
    // 从待审核列表中移除
    pendingDemands.value.splice(index, 1)
    localStorage.setItem('pendingDemands', JSON.stringify(pendingDemands.value))
    ElMessage.success('采购需求审核拒绝')
  }
}

// 查看供应信息详情
const viewDetails = (supply: PendingSupply) => {
  selectedSupply.value = supply
  showDetailDialog.value = true
}

// 查看采购需求详情
const viewDemandDetails = (demand: PendingDemand) => {
  selectedDemand.value = demand
  showDemandDetailDialog.value = true
}

// 下架供应信息
const removeSupply = (id: number) => {
  const index = publishedSupplies.value.findIndex(item => item.id === id)
  if (index !== -1) {
    // 获取要下架的商品
    const removedSupply = publishedSupplies.value[index]
    // 从已发布列表中移除
    publishedSupplies.value.splice(index, 1)
    localStorage.setItem('supplyList', JSON.stringify(publishedSupplies.value))
    // 添加到已下架列表
    removedSupplies.value.push(removedSupply)
    localStorage.setItem('removedSupplyList', JSON.stringify(removedSupplies.value))
    ElMessage.success('供应信息已下架')
  }
}

// 下架采购需求
const removeDemand = (id: number) => {
  const index = publishedDemands.value.findIndex(item => item.id === id)
  if (index !== -1) {
    // 获取要下架的采购需求
    const removedDemand = publishedDemands.value[index]
    // 从已发布列表中移除
    publishedDemands.value.splice(index, 1)
    localStorage.setItem('demandList', JSON.stringify(publishedDemands.value))
    // 添加到已下架列表
    removedDemands.value.push(removedDemand)
    localStorage.setItem('removedDemandList', JSON.stringify(removedDemands.value))
    ElMessage.success('采购需求已下架')
  }
}

// 上架供应信息
const restoreSupply = (supply: PendingSupply) => {
  const index = removedSupplies.value.findIndex(item => item.id === supply.id)
  if (index !== -1) {
    // 从已下架列表中移除
    removedSupplies.value.splice(index, 1)
    localStorage.setItem('removedSupplyList', JSON.stringify(removedSupplies.value))
    // 添加到已发布列表
    publishedSupplies.value.push(supply)
    localStorage.setItem('supplyList', JSON.stringify(publishedSupplies.value))
    ElMessage.success('供应信息已上架')
  }
}

// 上架采购需求
const restoreDemand = (demand: PendingDemand) => {
  const index = removedDemands.value.findIndex(item => item.id === demand.id)
  if (index !== -1) {
    // 从已下架列表中移除
    removedDemands.value.splice(index, 1)
    localStorage.setItem('removedDemandList', JSON.stringify(removedDemands.value))
    // 添加到已发布列表
    publishedDemands.value.push(demand)
    localStorage.setItem('demandList', JSON.stringify(publishedDemands.value))
    ElMessage.success('采购需求已上架')
  }
}

// 查看供应信息洽谈
const viewSupplyContactInfo = (activityId: number, title: string) => {
  currentActivityTitle.value = title
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactInfoList.value = contacts.filter((item: any) => item.activityId === activityId && item.type === 'supply')
  } else {
    contactInfoList.value = []
  }
  showContactInfoDialog.value = true
}

// 查看采购需求洽谈
const viewDemandContactInfo = (activityId: number, title: string) => {
  currentActivityTitle.value = title
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactInfoList.value = contacts.filter((item: any) => item.activityId === activityId && item.type === 'demand')
  } else {
    contactInfoList.value = []
  }
  showContactInfoDialog.value = true
}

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

// 获取类型标签
const getTypeLabel = (type: string) => {
  const typeMap: Record<string, string> = {
    'supply': '供应信息',
    'demand': '采购需求'
  }
  return typeMap[type] || type
}

// 组件挂载时加载数据
onMounted(() => {
  loadPendingData()
  // 每隔5秒刷新一次数据
  setInterval(loadPendingData, 5000)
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

.trading-management {
  padding: 0;
}

.trading-management h3 {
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
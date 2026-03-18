﻿﻿﻿﻿﻿﻿﻿﻿﻿﻿﻿﻿﻿<template>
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
        <div class="collective-management">
          <h3>集采集销管理</h3>
          
          <el-tabs v-model="activeTab" type="border-card">
            <!-- 集采活动管理 -->
            <el-tab-pane label="集采活动" name="purchase">
              <div class="tab-header">
                <el-button type="primary" @click="showAddPurchaseDialog">
                  <el-icon><Plus /></el-icon> 发布集采活动
                </el-button>
              </div>
              
              <el-table :data="[...purchaseList, ...purchaseDrafts]" style="width: 100%">
                <el-table-column prop="id" label="采购编号" width="100" />
                <el-table-column prop="title" label="活动标题" />
                <el-table-column prop="status" label="状态" width="120">
                  <template #default="scope">
                    <el-tag v-if="scope.row.isDraft" type="info">草稿</el-tag>
                    <el-tag type="primary" v-else-if="scope.row.status === 'ongoing'">进行中</el-tag>
                    <el-tag type="success" v-else-if="scope.row.status === 'finished'">已结束</el-tag>
                    <el-tag type="warning" v-else>即将开始</el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="startDate" label="发布日期" width="150">
                  <template #default="scope">
                    {{ formatDate(scope.row.startDate) }}
                  </template>
                </el-table-column>
                <el-table-column prop="deadline" label="有效期" width="150">
                  <template #default="scope">
                    {{ formatDate(scope.row.deadline) }}
                  </template>
                </el-table-column>
                <el-table-column prop="views" label="浏览量" width="100">
                  <template #default="scope">
                    {{ scope.row.isDraft ? '-' : scope.row.views }}
                  </template>
                </el-table-column>
                <el-table-column label="报名人数" width="100">
                  <template #default="scope">
                    {{ getJoinCount(scope.row.id) }}
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="250" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="editPurchase(scope.row)">
                      {{ scope.row.isDraft ? '编辑' : '编辑' }}
                    </el-button>
                    <el-button 
                      type="success" 
                      size="small" 
                      v-if="scope.row.isDraft"
                      @click="publishPurchaseDraft(scope.row.id)"
                    >
                      发布
                    </el-button>
                    <el-button 
                      type="info" 
                      size="small" 
                      v-if="!scope.row.isDraft"
                      @click="viewJoinInfo(scope.row.id, scope.row.title)"
                    >
                      查看报名
                    </el-button>
                    <el-button type="danger" size="small" @click="deletePurchase(scope.row.id, scope.row.isDraft)">
                      删除
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 集销活动管理 -->
            <el-tab-pane label="集销活动" name="sale">
              <div class="tab-header">
                <el-button type="primary" @click="showAddSaleDialog">
                  <el-icon><Plus /></el-icon> 发布集销活动
                </el-button>
              </div>
              
              <el-table :data="[...saleList, ...saleDrafts]" style="width: 100%">
                <el-table-column prop="id" label="销售编号" width="100" />
                <el-table-column prop="title" label="活动标题" />
                <el-table-column prop="status" label="状态" width="120">
                  <template #default="scope">
                    <el-tag v-if="scope.row.isDraft" type="info">草稿</el-tag>
                    <el-tag type="primary" v-else-if="scope.row.status === 'ongoing'">进行中</el-tag>
                    <el-tag type="success" v-else-if="scope.row.status === 'finished'">已结束</el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="startDate" label="发布日期" width="150">
                  <template #default="scope">
                    {{ formatDate(scope.row.startDate) }}
                  </template>
                </el-table-column>
                <el-table-column prop="views" label="浏览量" width="100">
                  <template #default="scope">
                    {{ scope.row.isDraft ? '-' : scope.row.views }}
                  </template>
                </el-table-column>
                <el-table-column label="报名人数" width="100">
                  <template #default="scope">
                    {{ getJoinCount(scope.row.id) }}
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="250" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="editSale(scope.row)">
                      {{ scope.row.isDraft ? '编辑' : '编辑' }}
                    </el-button>
                    <el-button 
                      type="success" 
                      size="small" 
                      v-if="scope.row.isDraft"
                      @click="publishSaleDraft(scope.row.id)"
                    >
                      发布
                    </el-button>
                    <el-button 
                      type="warning" 
                      size="small" 
                      v-if="!scope.row.isDraft"
                      @click="viewContactInfo(scope.row.id, scope.row.title)"
                    >
                      查看洽谈
                    </el-button>
                    <el-button type="danger" size="small" @click="deleteSale(scope.row.id, scope.row.isDraft)">
                      删除
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
          </el-tabs>

          <!-- 新增/编辑集采活动对话框 -->
          <el-dialog
            v-model="purchaseDialogVisible"
            :title="isEditPurchase ? '编辑集采活动' : '发布集采活动'"
            width="900px"
            :close-on-click-modal="false"
          >
            <el-form ref="purchaseFormRef" :model="purchaseForm" :rules="purchaseRules">
              <el-form-item label="活动标题" prop="title">
                <el-input v-model="purchaseForm.title" placeholder="请输入活动标题" />
              </el-form-item>
              <el-form-item label="状态" prop="status">
                <el-select v-model="purchaseForm.status" placeholder="请选择状态">
                  <el-option label="进行中" value="ongoing" />
                  <el-option label="已结束" value="finished" />
                  <el-option label="即将开始" value="upcoming" />
                </el-select>
              </el-form-item>
              <el-form-item label="发布日期" prop="startDate">
                <el-date-picker v-model="purchaseForm.startDate" type="date" placeholder="选择日期" style="width: 100%" />
              </el-form-item>
              <el-form-item label="有效期" prop="deadline">
                <el-date-picker v-model="purchaseForm.deadline" type="date" placeholder="选择日期" style="width: 100%" />
              </el-form-item>
              <el-form-item label="付款方式" prop="paymentMethod">
                <el-input v-model="purchaseForm.paymentMethod" placeholder="请输入付款方式" />
              </el-form-item>
              <el-form-item label="联系电话" prop="contactPhone">
                <el-input v-model="purchaseForm.contactPhone" placeholder="请输入联系电话" />
              </el-form-item>
              <el-form-item label="活动描述" prop="description">
                <el-input v-model="purchaseForm.description" type="textarea" placeholder="请输入活动描述" :rows="4" />
              </el-form-item>
              <el-form-item label="活动详情" prop="detail">
                <el-input v-model="purchaseForm.detail" type="textarea" placeholder="请输入活动详情" :rows="6" />
              </el-form-item>
              <el-form-item label="附件">
                <div class="upload-section">
                  <el-upload
                    class="upload-demo"
                    action="#"
                    :on-change="handlePurchaseFileChange"
                    :auto-upload="false"
                    multiple
                    :file-list="[]"
                    :show-file-list="false"
                  >
                    <el-button type="primary"><el-icon><Upload /></el-icon> 选择文件</el-button>
                  </el-upload>
                  <div class="upload-info">
                    <div class="el-upload__tip">
                      支持上传PDF、Word、Excel等文件
                    </div>
                  </div>
                  <div class="file-list">
                    <el-tag v-for="(file, index) in purchaseForm.attachments" :key="index" closable @close="removePurchaseFile(index)" class="file-tag">
                      <el-icon><Document /></el-icon>
                      <span>{{ file.name }}</span>
                    </el-tag>
                  </div>
                </div>
              </el-form-item>
              <el-form-item label="物料信息">
                <div class="material-section">
                  <el-button type="primary" size="small" @click="addMaterialItem" class="add-material-btn">
                    <el-icon><Plus /></el-icon> 添加物料
                  </el-button>
                  <el-table :data="purchaseForm.materialList" style="margin-top: 15px; max-width: 800px; overflow-x: auto;" class="material-table">
                    <el-table-column label="物料ID" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.id" placeholder="物料ID" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="物料编码" width="110">
                      <template #default="scope">
                        <el-input v-model="scope.row.code" placeholder="物料编码" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="物料名称" width="140">
                      <template #default="scope">
                        <el-input v-model="scope.row.name" placeholder="物料名称" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="规格型号" width="140">
                      <template #default="scope">
                        <el-input v-model="scope.row.spec" placeholder="规格型号" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="参考价格" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.price" placeholder="参考价格" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="最小购买数" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.minQuantity" placeholder="最小购买数" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="计量单位" width="70">
                      <template #default="scope">
                        <el-input v-model="scope.row.unit" placeholder="计量单位" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="操作" width="90">
                      <template #default="scope">
                        <el-button type="danger" size="small" @click="removeMaterialItem(scope.$index)">
                          删除
                        </el-button>
                      </template>
                    </el-table-column>
                  </el-table>
                </div>
              </el-form-item>
            </el-form>
            <template #footer>
              <span class="dialog-footer">
                <el-button @click="purchaseDialogVisible = false">取消</el-button>
                <el-button @click="savePurchaseDraft">保存草稿</el-button>
                <el-button type="primary" @click="savePurchase">发布</el-button>
              </span>
            </template>
          </el-dialog>

          <!-- 查看报名信息对话框 -->
          <el-dialog
            v-model="joinInfoDialogVisible"
            :title="`${currentActivityTitle} - 报名信息`"
            width="800px"
          >
            <el-table :data="joinInfoList" style="width: 100%">
              <el-table-column prop="userId" label="用户ID" width="150" />
              <el-table-column prop="joinDate" label="报名时间" width="200">
                <template #default="scope">
                  {{ formatDate(scope.row.joinDate) }}
                </template>
              </el-table-column>
            </el-table>
          </el-dialog>

          <!-- 查看洽谈信息对话框 -->
          <el-dialog
            v-model="contactInfoDialogVisible"
            :title="`${currentActivityTitle} - 业务洽谈信息`"
            width="800px"
          >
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

          <!-- 新增/编辑集销活动对话框 -->
          <el-dialog
            v-model="saleDialogVisible"
            :title="isEditSale ? '编辑集销活动' : '发布集销活动'"
            width="900px"
            :close-on-click-modal="false"
          >
            <el-form ref="saleFormRef" :model="saleForm" :rules="saleRules">
              <el-form-item label="活动标题" prop="title">
                <el-input v-model="saleForm.title" placeholder="请输入活动标题" />
              </el-form-item>
              <el-form-item label="状态" prop="status">
                <el-select v-model="saleForm.status" placeholder="请选择状态">
                  <el-option label="进行中" value="ongoing" />
                  <el-option label="已结束" value="finished" />
                </el-select>
              </el-form-item>
              <el-form-item label="发布日期" prop="startDate">
                <el-date-picker v-model="saleForm.startDate" type="date" placeholder="选择日期" style="width: 100%" />
              </el-form-item>
              <el-form-item label="付款方式" prop="paymentMethod">
                <el-input v-model="saleForm.paymentMethod" placeholder="请输入付款方式" />
              </el-form-item>
              <el-form-item label="是否可协商" prop="negotiable">
                <el-switch v-model="saleForm.negotiable" />
              </el-form-item>
              <el-form-item label="商品信息" prop="productInfo">
                <el-input v-model="saleForm.productInfo" placeholder="请输入商品信息" />
              </el-form-item>
              <el-form-item label="联系电话" prop="contactPhone">
                <el-input v-model="saleForm.contactPhone" placeholder="请输入联系电话" />
              </el-form-item>
              <el-form-item label="活动描述" prop="description">
                <el-input v-model="saleForm.description" type="textarea" placeholder="请输入活动描述" :rows="4" />
              </el-form-item>
              <el-form-item label="活动详情" prop="detail">
                <el-input v-model="saleForm.detail" type="textarea" placeholder="请输入活动详情" :rows="6" />
              </el-form-item>
              <el-form-item label="附件">
                <div class="upload-section">
                  <el-upload
                    class="upload-demo"
                    action="#"
                    :on-change="handleSaleFileChange"
                    :auto-upload="false"
                    multiple
                    :file-list="[]"
                    :show-file-list="false"
                  >
                    <el-button type="primary"><el-icon><Upload /></el-icon> 选择文件</el-button>
                  </el-upload>
                  <div class="upload-info">
                    <div class="el-upload__tip">
                      支持上传PDF、Word、Excel等文件
                    </div>
                  </div>
                  <div class="file-list">
                    <el-tag v-for="(file, index) in saleForm.attachments" :key="index" closable @close="removeSaleFile(index)" class="file-tag">
                      <el-icon><Document /></el-icon>
                      <span>{{ file.name }}</span>
                    </el-tag>
                  </div>
                </div>
              </el-form-item>
              <el-form-item label="商品信息">
                <div class="material-section">
                  <el-button type="primary" size="small" @click="addProductItem" class="add-material-btn">
                    <el-icon><Plus /></el-icon> 添加商品
                  </el-button>
                  <el-table :data="saleForm.productList" style="margin-top: 15px; max-width: 800px; overflow-x: auto;" class="material-table">
                    <el-table-column label="商品ID" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.id" placeholder="商品ID" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="商品名称" width="160">
                      <template #default="scope">
                        <el-input v-model="scope.row.name" placeholder="商品名称" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="规格型号" width="160">
                      <template #default="scope">
                        <el-input v-model="scope.row.spec" placeholder="规格型号" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="数量" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.quantity" placeholder="数量" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="最低售价" width="90">
                      <template #default="scope">
                        <el-input v-model="scope.row.minPrice" placeholder="最低售价" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="计量单位" width="70">
                      <template #default="scope">
                        <el-input v-model="scope.row.unit" placeholder="计量单位" size="small" />
                      </template>
                    </el-table-column>
                    <el-table-column label="操作" width="90">
                      <template #default="scope">
                        <el-button type="danger" size="small" @click="removeProductItem(scope.$index)">
                          删除
                        </el-button>
                      </template>
                    </el-table-column>
                  </el-table>
                </div>
              </el-form-item>
            </el-form>
            <template #footer>
              <span class="dialog-footer">
                <el-button @click="saleDialogVisible = false">取消</el-button>
                <el-button @click="saveSaleDraft">保存草稿</el-button>
                <el-button type="primary" @click="saveSale">发布</el-button>
              </span>
            </template>
          </el-dialog>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Management, HomeFilled, ShoppingCart, Link, 
  Tools, Van, Money, User, Setting, Switch, ArrowDown,
  Plus, Upload, Document
} from '@element-plus/icons-vue'

const router = useRouter()
const activeMenu = ref('collective')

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
  return titles[activeMenu.value as keyof typeof titles] || '集采集销管理'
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

interface Material {
  id: string
  code: string
  name: string
  spec: string
  price: string
  minQuantity: string
  unit: string
}

interface Product {
  id: string
  name: string
  spec: string
  quantity: string
  minPrice: string
  unit: string
}

interface PurchaseActivity {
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

interface SaleActivity {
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

interface JoinInfo {
  userId: string
  joinDate: string
}

interface ContactInfo {
  activityId: number
  activityTitle: string
  contactDate: string
  userId: string
  contactName: string
  contactPhone: string
}

// 标签页状态
const activeTab = ref('purchase')

// 集采活动数据
const purchaseList = ref<PurchaseActivity[]>([
  {
    id: 1,
    title: '钢材集中采购活动 - 2024年第一季度',
    status: 'ongoing',
    startDate: '2024-01-15',
    deadline: '2024-02-15',
    paymentMethod: '货到付款/月结',
    contactPhone: '400-888-8888',
    description: '本次集中采购面向建筑行业，采购优质钢材，预计总量5000吨，欢迎有资质的供应商参与报价。',
    detail: '详细描述...',
    attachments: [
      { name: '采购需求清单.pdf', url: '#' },
      { name: '供应商资质要求.docx', url: '#' }
    ],
    materialList: [
      { id: 'M001', code: 'ST001', name: '螺纹钢', spec: 'HRB400E Φ20mm', price: '4500', minQuantity: '10', unit: '吨' }
    ],
    views: 1234,
    isDraft: false
  }
])

// 集销活动数据
const saleList = ref<SaleActivity[]>([
  {
    id: 1,
    title: '农产品集中销售 - 新鲜水果专场',
    status: 'ongoing',
    startDate: '2024-01-20',
    paymentMethod: '现款现货',
    negotiable: true,
    contactPhone: '400-888-8890',
    description: '优质农产品集中销售，产地直供，品质保证，欢迎批发商采购。',
    detail: '详细描述...',
    attachments: [
      { name: '产品图片.zip', url: '#' },
      { name: '质检报告.pdf', url: '#' }
    ],
    productList: [
      { id: 'P001', name: '苹果', spec: '红富士 80#', quantity: '5000斤', minPrice: '3.5元/斤', unit: '斤' }
    ],
    productInfo: '新鲜水果',
    views: 567,
    isDraft: false
  }
])

// 草稿数据
const purchaseDrafts = ref<PurchaseActivity[]>([])
const saleDrafts = ref<SaleActivity[]>([])

// 报名信息对话框状态
const joinInfoDialogVisible = ref(false)
const currentActivityTitle = ref('')
const joinInfoList = ref<JoinInfo[]>([])

// 洽谈信息对话框状态
const contactInfoDialogVisible = ref(false)
const contactInfoList = ref<ContactInfo[]>([])

// 集采对话框状态
const purchaseDialogVisible = ref(false)
const isEditPurchase = ref(false)
const purchaseFormRef = ref()
const purchaseForm = reactive<PurchaseActivity>({
  id: 0,
  title: '',
  status: 'ongoing',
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

const purchaseRules = {
  title: [{ required: true, message: '请输入活动标题', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
  startDate: [{ required: true, message: '请选择发布日期', trigger: 'change' }],
  deadline: [{ required: true, message: '请选择有效期', trigger: 'change' }],
  paymentMethod: [{ required: true, message: '请输入付款方式', trigger: 'blur' }],
  contactPhone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  description: [{ required: true, message: '请输入活动描述', trigger: 'blur' }],
  detail: [{ required: true, message: '请输入活动详情', trigger: 'blur' }]
}

// 集销对话框状态
const saleDialogVisible = ref(false)
const isEditSale = ref(false)
const saleFormRef = ref()
const saleForm = reactive<SaleActivity>({
  id: 0,
  title: '',
  status: 'ongoing',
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

const saleRules = {
  title: [{ required: true, message: '请输入活动标题', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
  startDate: [{ required: true, message: '请选择发布日期', trigger: 'change' }],
  paymentMethod: [{ required: true, message: '请输入付款方式', trigger: 'blur' }],
  productInfo: [{ required: true, message: '请输入商品信息', trigger: 'blur' }],
  contactPhone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  description: [{ required: true, message: '请输入活动描述', trigger: 'blur' }],
  detail: [{ required: true, message: '请输入活动详情', trigger: 'blur' }]
}

// 显示新增集采对话框
const showAddPurchaseDialog = () => {
  isEditPurchase.value = false
  Object.assign(purchaseForm, {
    id: 0,
    title: '',
    status: 'ongoing',
    startDate: '',
    deadline: '',
    paymentMethod: '',
    contactPhone: '',
    description: '',
    detail: '',
    attachments: [],
    materialList: []
  })
  purchaseDialogVisible.value = true
}

// 显示新增集销对话框
const showAddSaleDialog = () => {
  isEditSale.value = false
  Object.assign(saleForm, {
    id: 0,
    title: '',
    status: 'ongoing',
    startDate: '',
    paymentMethod: '',
    negotiable: false,
    contactPhone: '',
    description: '',
    detail: '',
    attachments: [],
    productList: [],
    productInfo: ''
  })
  saleDialogVisible.value = true
}

// 编辑集采活动或草稿
const editPurchase = (item: any) => {
  isEditPurchase.value = true
  Object.assign(purchaseForm, { ...item })
  purchaseDialogVisible.value = true
}

// 编辑集销活动或草稿
const editSale = (item: any) => {
  isEditSale.value = true
  Object.assign(saleForm, { ...item })
  saleDialogVisible.value = true
}

// 删除集采活动或草稿
const deletePurchase = (id: number, isDraft: boolean = false) => {
  ElMessageBox.confirm('确定要删除吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    if (isDraft) {
      const index = purchaseDrafts.value.findIndex(item => item.id === id)
      if (index !== -1) {
        purchaseDrafts.value.splice(index, 1)
        ElMessage.success('草稿删除成功')
      }
    } else {
      const index = purchaseList.value.findIndex(item => item.id === id)
      if (index !== -1) {
        purchaseList.value.splice(index, 1)
        ElMessage.success('删除成功')
        // 更新localStorage
        localStorage.setItem('purchaseList', JSON.stringify(purchaseList.value))
      }
    }
  })
}

// 删除集销活动或草稿
const deleteSale = (id: number, isDraft: boolean = false) => {
  ElMessageBox.confirm('确定要删除吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    if (isDraft) {
      const index = saleDrafts.value.findIndex(item => item.id === id)
      if (index !== -1) {
        saleDrafts.value.splice(index, 1)
        ElMessage.success('草稿删除成功')
      }
    } else {
      const index = saleList.value.findIndex(item => item.id === id)
      if (index !== -1) {
        saleList.value.splice(index, 1)
        ElMessage.success('删除成功')
        // 更新localStorage
        localStorage.setItem('saleList', JSON.stringify(saleList.value))
      }
    }
  })
}

// 发布集采草稿
const publishPurchaseDraft = (id: number) => {
  const index = purchaseDrafts.value.findIndex(item => item.id === id)
  if (index !== -1) {
    const draft = purchaseDrafts.value[index]
    // 移除草稿标记，设置浏览量为0
    const newActivity = { ...draft, isDraft: false, views: 0 }
    // 分配新的活动ID
    newActivity.id = purchaseList.value.length > 0 ? Math.max(...purchaseList.value.map(item => item.id)) + 1 : 1
    // 添加到活动列表
    purchaseList.value.push(newActivity)
    // 从草稿列表中删除
    purchaseDrafts.value.splice(index, 1)
    // 更新localStorage
    localStorage.setItem('purchaseList', JSON.stringify(purchaseList.value))
    ElMessage.success('发布成功')
  }
}

// 发布集销草稿
const publishSaleDraft = (id: number) => {
  const index = saleDrafts.value.findIndex(item => item.id === id)
  if (index !== -1) {
    const draft = saleDrafts.value[index]
    // 移除草稿标记，设置浏览量为0
    const newActivity = { ...draft, isDraft: false, views: 0 }
    // 分配新的活动ID
    newActivity.id = saleList.value.length > 0 ? Math.max(...saleList.value.map(item => item.id)) + 1 : 1
    // 添加到活动列表
    saleList.value.push(newActivity)
    // 从草稿列表中删除
    saleDrafts.value.splice(index, 1)
    // 更新localStorage
    localStorage.setItem('saleList', JSON.stringify(saleList.value))
    ElMessage.success('发布成功')
  }
}

// 保存集采活动
const savePurchase = async () => {
  if (!purchaseFormRef.value) return
  await purchaseFormRef.value.validate((valid: boolean) => {
    if (valid) {
      if (isEditPurchase.value) {
        // 编辑模式
        const index = purchaseList.value.findIndex(item => item.id === purchaseForm.id)
        if (index !== -1) {
          purchaseList.value[index] = { ...purchaseForm }
          ElMessage.success('编辑成功')
        }
      } else {
        // 新增模式
        const newId = purchaseList.value.length > 0 ? Math.max(...purchaseList.value.map(item => item.id)) + 1 : 1
        purchaseForm.id = newId
        purchaseForm.views = 0
        purchaseList.value.push({ ...purchaseForm })
        ElMessage.success('发布成功')
      }
      // 保存到localStorage
      localStorage.setItem('purchaseList', JSON.stringify(purchaseList.value))
      purchaseDialogVisible.value = false
    }
  })
}

// 保存集销活动
const saveSale = async () => {
  if (!saleFormRef.value) return
  await saleFormRef.value.validate((valid: boolean) => {
    if (valid) {
      if (isEditSale.value) {
        // 编辑模式
        const index = saleList.value.findIndex(item => item.id === saleForm.id)
        if (index !== -1) {
          saleList.value[index] = { ...saleForm }
          ElMessage.success('编辑成功')
        }
      } else {
        // 新增模式
        const newId = saleList.value.length > 0 ? Math.max(...saleList.value.map(item => item.id)) + 1 : 1
        saleForm.id = newId
        saleForm.views = 0
        saleList.value.push({ ...saleForm })
        ElMessage.success('发布成功')
      }
      // 保存到localStorage
      localStorage.setItem('saleList', JSON.stringify(saleList.value))
      saleDialogVisible.value = false
    }
  })
}

// 处理集采文件上传
const handlePurchaseFileChange = (_file: any, fileList: any) => {
  // 清空现有附件，只保留最新选择的文件
  purchaseForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    purchaseForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 处理集销文件上传
const handleSaleFileChange = (_file: any, fileList: any) => {
  // 清空现有附件，只保留最新选择的文件
  saleForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    saleForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除集采文件
const removePurchaseFile = (index: number) => {
  purchaseForm.attachments.splice(index, 1)
}

// 删除集销文件
const removeSaleFile = (index: number) => {
  saleForm.attachments.splice(index, 1)
}

// 添加物料项
const addMaterialItem = () => {
  purchaseForm.materialList.push({
    id: '',
    code: '',
    name: '',
    spec: '',
    price: '',
    minQuantity: '',
    unit: ''
  })
}

// 删除物料项
const removeMaterialItem = (index: number) => {
  purchaseForm.materialList.splice(index, 1)
}

// 添加商品项
const addProductItem = () => {
  saleForm.productList.push({
    id: '',
    name: '',
    spec: '',
    quantity: '',
    minPrice: '',
    unit: ''
  })
}

// 删除商品项
const removeProductItem = (index: number) => {
  saleForm.productList.splice(index, 1)
}

// 保存集采草稿
const savePurchaseDraft = () => {
  if (isEditPurchase.value) {
    // 编辑模式，更新草稿
    const index = purchaseDrafts.value.findIndex(item => item.id === purchaseForm.id)
    if (index !== -1) {
      purchaseDrafts.value[index] = { ...purchaseForm, isDraft: true }
      ElMessage.success('草稿已更新')
    } else {
      // 如果是从已发布的活动编辑，创建新草稿
      const newId = purchaseDrafts.value.length > 0 ? Math.max(...purchaseDrafts.value.map(item => item.id)) + 1 : 1
      purchaseForm.id = newId
      purchaseDrafts.value.push({ ...purchaseForm, isDraft: true })
      ElMessage.success('草稿已保存')
    }
  } else {
    // 新增模式，创建新草稿
    const newId = purchaseDrafts.value.length > 0 ? Math.max(...purchaseDrafts.value.map(item => item.id)) + 1 : 1
    purchaseForm.id = newId
    purchaseDrafts.value.push({ ...purchaseForm, isDraft: true })
    ElMessage.success('草稿已保存')
  }
  purchaseDialogVisible.value = false
}

// 保存集销草稿
const saveSaleDraft = () => {
  if (isEditSale.value) {
    // 编辑模式，更新草稿
    const index = saleDrafts.value.findIndex(item => item.id === saleForm.id)
    if (index !== -1) {
      saleDrafts.value[index] = { ...saleForm, isDraft: true }
      ElMessage.success('草稿已更新')
    } else {
      // 如果是从已发布的活动编辑，创建新草稿
      const newId = saleDrafts.value.length > 0 ? Math.max(...saleDrafts.value.map(item => item.id)) + 1 : 1
      saleForm.id = newId
      saleDrafts.value.push({ ...saleForm, isDraft: true })
      ElMessage.success('草稿已保存')
    }
  } else {
    // 新增模式，创建新草稿
    const newId = saleDrafts.value.length > 0 ? Math.max(...saleDrafts.value.map(item => item.id)) + 1 : 1
    saleForm.id = newId
    saleDrafts.value.push({ ...saleForm, isDraft: true })
    ElMessage.success('草稿已保存')
  }
  saleDialogVisible.value = false
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
}

// 获取报名人数
const getJoinCount = (activityId: number) => {
  const joinInfo = localStorage.getItem('joinInfo')
  if (!joinInfo) return 0
  const joins = JSON.parse(joinInfo)
  return joins.filter((item: any) => item.activityId === activityId).length
}

// 查看报名信息
const viewJoinInfo = (activityId: number, title: string) => {
  currentActivityTitle.value = title
  const joinInfo = localStorage.getItem('joinInfo')
  if (joinInfo) {
    const joins = JSON.parse(joinInfo)
    joinInfoList.value = joins.filter((item: any) => item.activityId === activityId)
  } else {
    joinInfoList.value = []
  }
  joinInfoDialogVisible.value = true
}

// 查看洽谈信息
const viewContactInfo = (activityId: number, title: string) => {
  currentActivityTitle.value = title
  const contactInfo = localStorage.getItem('contactInfo')
  if (contactInfo) {
    const contacts = JSON.parse(contactInfo)
    contactInfoList.value = contacts.filter((item: any) => item.activityId === activityId)
  } else {
    contactInfoList.value = []
  }
  contactInfoDialogVisible.value = true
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

.collective-management {
  padding: 0;
}

.collective-management h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 20px;
}

.tab-header {
  margin-bottom: 20px;
  display: flex;
  justify-content: flex-end;
}

.file-list {
  margin-top: 15px;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  max-width: 100%;
  overflow-x: auto;
}

.file-tag {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  background-color: #f0f9eb;
  border-color: #b7eb8f;
  color: #52c41a;
  font-size: 14px;
  border-radius: 4px;
  transition: all 0.3s;
  max-width: 400px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-tag:hover {
  background-color: #e6f7ff;
  border-color: #91d5ff;
  color: #1890ff;
}

.upload-section {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.upload-info {
  margin-top: 5px;
}

.upload-info .el-upload__tip {
  font-size: 12px;
  color: #909399;
  margin-top: 0;
}

.material-section {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.add-material-btn {
  align-self: flex-start;
}

.material-table {
  border: 1px solid #ebeef5;
  border-radius: 4px;
  overflow: hidden;
}

.material-table .el-table__header-wrapper th {
  background-color: #f5f7fa;
  font-weight: 500;
}

.material-table .el-table__body-wrapper {
  background-color: #fff;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}
</style>

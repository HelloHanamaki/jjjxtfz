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
        <div class="finance-management">
          <h3>金融服务管理</h3>
          
          <el-tabs v-model="activeTab" type="border-card">
            <!-- 贷款产品管理 -->
            <el-tab-pane label="贷款产品" name="loan">
              <div class="tab-header">
                <el-button type="primary" @click="showAddLoanDialog">
                  <el-icon><Plus /></el-icon> 发布贷款产品
                </el-button>
              </div>
              
              <el-table :data="[...loanList, ...loanDrafts]" style="width: 100%">
                <el-table-column prop="id" label="产品编号" width="100" />
                <el-table-column prop="name" label="产品名称" />
                <el-table-column prop="type" label="产品类型" width="120">
                  <template #default="scope">
                    <el-tag v-if="scope.row.isDraft" type="info">草稿</el-tag>
                    <el-tag v-else :type="getTypeTagType(scope.row.type)">
                      {{ getTypeLabel(scope.row.type) }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="amount" label="额度" width="150" />
                <el-table-column prop="rate" label="利率" width="100" />
                <el-table-column prop="term" label="期限" width="100" />
                <el-table-column prop="provider" label="提供商" width="150" />
                <el-table-column label="操作" width="250" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="editLoan(scope.row)">
                      {{ scope.row.isDraft ? '编辑' : '编辑' }}
                    </el-button>
                    <el-button 
                      type="success" 
                      size="small" 
                      v-if="scope.row.isDraft"
                      @click="publishLoanDraft(scope.row.id)"
                    >
                      发布
                    </el-button>
                    <el-button type="danger" size="small" @click="deleteLoan(scope.row.id, scope.row.isDraft)">
                      删除
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 保险产品管理 -->
            <el-tab-pane label="保险产品" name="insurance">
              <div class="tab-header">
                <el-button type="primary" @click="showAddInsuranceDialog">
                  <el-icon><Plus /></el-icon> 发布保险产品
                </el-button>
              </div>
              
              <el-table :data="[...insuranceList, ...insuranceDrafts]" style="width: 100%">
                <el-table-column prop="id" label="产品编号" width="100" />
                <el-table-column prop="name" label="产品名称" />
                <el-table-column prop="type" label="保险类型" width="120" />
                <el-table-column prop="coverage" label="保额" width="150" />
                <el-table-column prop="premium" label="保费" width="100" />
                <el-table-column prop="provider" label="提供商" width="150" />
                <el-table-column label="操作" width="250" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="editInsurance(scope.row)">
                      {{ scope.row.isDraft ? '编辑' : '编辑' }}
                    </el-button>
                    <el-button 
                      type="success" 
                      size="small" 
                      v-if="scope.row.isDraft"
                      @click="publishInsuranceDraft(scope.row.id)"
                    >
                      发布
                    </el-button>
                    <el-button type="danger" size="small" @click="deleteInsurance(scope.row.id, scope.row.isDraft)">
                      删除
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 融资产品管理 -->
            <el-tab-pane label="融资产品" name="financing">
              <div class="tab-header">
                <el-button type="primary" @click="showAddFinancingDialog">
                  <el-icon><Plus /></el-icon> 发布融资产品
                </el-button>
              </div>
              
              <el-table :data="[...financingList, ...financingDrafts]" style="width: 100%">
                <el-table-column prop="id" label="产品编号" width="100" />
                <el-table-column prop="name" label="产品名称" />
                <el-table-column prop="type" label="融资类型" width="120" />
                <el-table-column prop="amount" label="融资金额" width="150" />
                <el-table-column prop="equity" label="股权比例" width="100" />
                <el-table-column prop="provider" label="提供商" width="150" />
                <el-table-column label="操作" width="250" fixed="right">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="editFinancing(scope.row)">
                      {{ scope.row.isDraft ? '编辑' : '编辑' }}
                    </el-button>
                    <el-button 
                      type="success" 
                      size="small" 
                      v-if="scope.row.isDraft"
                      @click="publishFinancingDraft(scope.row.id)"
                    >
                      发布
                    </el-button>
                    <el-button type="danger" size="small" @click="deleteFinancing(scope.row.id, scope.row.isDraft)">
                      删除
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>




          </el-tabs>

          <!-- 新增/编辑贷款产品对话框 -->
          <el-dialog
            v-model="loanDialogVisible"
            :title="isEditLoan ? '编辑贷款产品' : '发布贷款产品'"
            width="900px"
            :close-on-click-modal="false"
          >
            <el-form ref="loanFormRef" :model="loanForm" :rules="loanRules">
              <el-form-item label="产品名称" prop="name">
                <el-input v-model="loanForm.name" placeholder="请输入产品名称" />
              </el-form-item>
              <el-form-item label="产品类型" prop="type">
                <el-select v-model="loanForm.type" placeholder="请选择产品类型">
                  <el-option label="银行产品" value="bank" />
                  <el-option label="金融机构" value="finance" />
                </el-select>
              </el-form-item>
              <el-form-item label="额度" prop="amount">
                <el-input v-model="loanForm.amount" placeholder="请输入额度" />
              </el-form-item>
              <el-form-item label="利率" prop="rate">
                <el-input v-model="loanForm.rate" placeholder="请输入利率" />
              </el-form-item>
              <el-form-item label="期限" prop="term">
                <el-input v-model="loanForm.term" placeholder="请输入期限" />
              </el-form-item>
              <el-form-item label="申请条件" prop="conditions">
                <el-input v-model="loanForm.conditions" type="textarea" placeholder="请输入申请条件" :rows="3" />
              </el-form-item>
              <el-form-item label="所需材料" prop="requiredMaterials">
                <el-input v-model="loanForm.requiredMaterials" type="textarea" placeholder="请输入所需材料" :rows="3" />
              </el-form-item>
              <el-form-item label="提供商" prop="provider">
                <el-input v-model="loanForm.provider" placeholder="请输入提供商" />
              </el-form-item>
              <el-form-item label="附件">
                <div class="upload-section">
                  <el-upload
                    class="upload-demo"
                    action="#"
                    :on-change="handleLoanFileChange"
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
                    <el-tag v-for="(file, index) in loanForm.attachments" :key="index" closable @close="removeLoanFile(index)" class="file-tag">
                      <el-icon><Document /></el-icon>
                      <span>{{ file.name }}</span>
                    </el-tag>
                  </div>
                </div>
              </el-form-item>
            </el-form>
            <template #footer>
              <span class="dialog-footer">
                <el-button @click="loanDialogVisible = false">取消</el-button>
                <el-button @click="saveLoanDraft">保存草稿</el-button>
                <el-button type="primary" @click="saveLoan">发布</el-button>
              </span>
            </template>
          </el-dialog>

          <!-- 新增/编辑保险产品对话框 -->
          <el-dialog
            v-model="insuranceDialogVisible"
            :title="isEditInsurance ? '编辑保险产品' : '发布保险产品'"
            width="900px"
            :close-on-click-modal="false"
          >
            <el-form ref="insuranceFormRef" :model="insuranceForm" :rules="insuranceRules">
              <el-form-item label="产品名称" prop="name">
                <el-input v-model="insuranceForm.name" placeholder="请输入产品名称" />
              </el-form-item>
              <el-form-item label="保险类型" prop="type">
                <el-input v-model="insuranceForm.type" placeholder="请输入保险类型" />
              </el-form-item>
              <el-form-item label="保额" prop="coverage">
                <el-input v-model="insuranceForm.coverage" placeholder="请输入保额" />
              </el-form-item>
              <el-form-item label="保费" prop="premium">
                <el-input v-model="insuranceForm.premium" placeholder="请输入保费" />
              </el-form-item>
              <el-form-item label="申请条件" prop="conditions">
                <el-input v-model="insuranceForm.conditions" type="textarea" placeholder="请输入申请条件" :rows="3" />
              </el-form-item>
              <el-form-item label="所需材料" prop="requiredMaterials">
                <el-input v-model="insuranceForm.requiredMaterials" type="textarea" placeholder="请输入所需材料" :rows="3" />
              </el-form-item>
              <el-form-item label="提供商" prop="provider">
                <el-input v-model="insuranceForm.provider" placeholder="请输入提供商" />
              </el-form-item>
              <el-form-item label="附件">
                <div class="upload-section">
                  <el-upload
                    class="upload-demo"
                    action="#"
                    :on-change="handleInsuranceFileChange"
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
                    <el-tag v-for="(file, index) in insuranceForm.attachments" :key="index" closable @close="removeInsuranceFile(index)" class="file-tag">
                      <el-icon><Document /></el-icon>
                      <span>{{ file.name }}</span>
                    </el-tag>
                  </div>
                </div>
              </el-form-item>
            </el-form>
            <template #footer>
              <span class="dialog-footer">
                <el-button @click="insuranceDialogVisible = false">取消</el-button>
                <el-button @click="saveInsuranceDraft">保存草稿</el-button>
                <el-button type="primary" @click="saveInsurance">发布</el-button>
              </span>
            </template>
          </el-dialog>

          <!-- 新增/编辑融资产品对话框 -->
          <el-dialog
            v-model="financingDialogVisible"
            :title="isEditFinancing ? '编辑融资产品' : '发布融资产品'"
            width="900px"
            :close-on-click-modal="false"
          >
            <el-form ref="financingFormRef" :model="financingForm" :rules="financingRules">
              <el-form-item label="产品名称" prop="name">
                <el-input v-model="financingForm.name" placeholder="请输入产品名称" />
              </el-form-item>
              <el-form-item label="融资类型" prop="type">
                <el-input v-model="financingForm.type" placeholder="请输入融资类型" />
              </el-form-item>
              <el-form-item label="融资金额" prop="amount">
                <el-input v-model="financingForm.amount" placeholder="请输入融资金额" />
              </el-form-item>
              <el-form-item label="股权比例" prop="equity">
                <el-input v-model="financingForm.equity" placeholder="请输入股权比例" />
              </el-form-item>
              <el-form-item label="申请条件" prop="conditions">
                <el-input v-model="financingForm.conditions" type="textarea" placeholder="请输入申请条件" :rows="3" />
              </el-form-item>
              <el-form-item label="所需材料" prop="requiredMaterials">
                <el-input v-model="financingForm.requiredMaterials" type="textarea" placeholder="请输入所需材料" :rows="3" />
              </el-form-item>
              <el-form-item label="提供商" prop="provider">
                <el-input v-model="financingForm.provider" placeholder="请输入提供商" />
              </el-form-item>
              <el-form-item label="附件">
                <div class="upload-section">
                  <el-upload
                    class="upload-demo"
                    action="#"
                    :on-change="handleFinancingFileChange"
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
                    <el-tag v-for="(file, index) in financingForm.attachments" :key="index" closable @close="removeFinancingFile(index)" class="file-tag">
                      <el-icon><Document /></el-icon>
                      <span>{{ file.name }}</span>
                    </el-tag>
                  </div>
                </div>
              </el-form-item>
            </el-form>
            <template #footer>
              <span class="dialog-footer">
                <el-button @click="financingDialogVisible = false">取消</el-button>
                <el-button @click="saveFinancingDraft">保存草稿</el-button>
                <el-button type="primary" @click="saveFinancing">发布</el-button>
              </span>
            </template>
          </el-dialog>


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
  Plus, Upload, Document
} from '@element-plus/icons-vue'

const router = useRouter()
const activeMenu = ref('finance')
const activeTab = ref('loan')

// 产品数据
const loanList = ref<any[]>([])
const loanDrafts = ref<any[]>([])
const insuranceList = ref<any[]>([])
const insuranceDrafts = ref<any[]>([])
const financingList = ref<any[]>([])
const financingDrafts = ref<any[]>([])



// 产品对话框控制
const loanDialogVisible = ref(false)
const insuranceDialogVisible = ref(false)
const financingDialogVisible = ref(false)
const isEditLoan = ref(false)
const isEditInsurance = ref(false)
const isEditFinancing = ref(false)

// 产品表单
const loanFormRef = ref()
const insuranceFormRef = ref()
const financingFormRef = ref()

// 产品表单数据
const loanForm = ref({
  id: 0,
  name: '',
  type: 'bank',
  amount: '',
  rate: '',
  term: '',
  conditions: '',
  requiredMaterials: '',
  provider: '',
  attachments: []
})

const insuranceForm = ref({
  id: 0,
  name: '',
  type: '',
  coverage: '',
  premium: '',
  conditions: '',
  requiredMaterials: '',
  provider: '',
  attachments: []
})

const financingForm = ref({
  id: 0,
  name: '',
  type: '',
  amount: '',
  equity: '',
  conditions: '',
  requiredMaterials: '',
  provider: '',
  attachments: []
})

// 表单验证规则
const loanRules = {
  name: [{ required: true, message: '请输入产品名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择产品类型', trigger: 'change' }],
  amount: [{ required: true, message: '请输入额度', trigger: 'blur' }],
  rate: [{ required: true, message: '请输入利率', trigger: 'blur' }],
  term: [{ required: true, message: '请输入期限', trigger: 'blur' }],
  conditions: [{ required: true, message: '请输入申请条件', trigger: 'blur' }],
  requiredMaterials: [{ required: true, message: '请输入所需材料', trigger: 'blur' }],
  provider: [{ required: true, message: '请输入提供商', trigger: 'blur' }]
}

const insuranceRules = {
  name: [{ required: true, message: '请输入产品名称', trigger: 'blur' }],
  type: [{ required: true, message: '请输入保险类型', trigger: 'blur' }],
  coverage: [{ required: true, message: '请输入保额', trigger: 'blur' }],
  premium: [{ required: true, message: '请输入保费', trigger: 'blur' }],
  conditions: [{ required: true, message: '请输入申请条件', trigger: 'blur' }],
  requiredMaterials: [{ required: true, message: '请输入所需材料', trigger: 'blur' }],
  provider: [{ required: true, message: '请输入提供商', trigger: 'blur' }]
}

const financingRules = {
  name: [{ required: true, message: '请输入产品名称', trigger: 'blur' }],
  type: [{ required: true, message: '请输入融资类型', trigger: 'blur' }],
  amount: [{ required: true, message: '请输入融资金额', trigger: 'blur' }],
  equity: [{ required: true, message: '请输入股权比例', trigger: 'blur' }],
  conditions: [{ required: true, message: '请输入申请条件', trigger: 'blur' }],
  requiredMaterials: [{ required: true, message: '请输入所需材料', trigger: 'blur' }],
  provider: [{ required: true, message: '请输入提供商', trigger: 'blur' }]
}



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
  return titles[activeMenu.value] || '金融服务管理'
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

// 加载产品数据
const loadProductData = async () => {
  try {
    const token = localStorage.getItem('adminToken')
    const response = await fetch('http://localhost:8000/api/backend-admin/finance/', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    })
    
    if (!response.ok) {
      if (response.status === 401) {
        ElMessage.error('认证失败，请重新登录')
        // 跳转到登录页面
        setTimeout(() => {
          router.push('/admin/login')
        }, 1500)
      } else {
        // API请求失败时使用本地存储数据
        loadFromLocalStorage()
      }
      return
    }
    
    const data = await response.json()
    
    // 过滤并分类产品，映射数据结构
    loanList.value = data
      .filter((item: any) => item.type === 'loan')
      .map((item: any) => ({
        id: item.id,
        name: item.title,
        type: item.type,
        amount: item.amount || '',
        rate: item.rate || '',
        term: item.term || '',
        conditions: item.conditions || '',
        requiredMaterials: item.required_materials || '',
        provider: item.provider || '',
        attachments: []
      }))
    
    insuranceList.value = data
      .filter((item: any) => item.type === 'insurance')
      .map((item: any) => ({
        id: item.id,
        name: item.title,
        type: item.type,
        coverage: item.coverage || '',
        premium: item.premium || '',
        conditions: item.conditions || '',
        requiredMaterials: item.required_materials || '',
        provider: item.provider || '',
        attachments: []
      }))
    
    financingList.value = data
      .filter((item: any) => item.type === 'financing')
      .map((item: any) => ({
        id: item.id,
        name: item.title,
        type: item.type,
        amount: item.amount || '',
        equity: item.equity || '',
        conditions: item.conditions || '',
        requiredMaterials: item.required_materials || '',
        provider: item.provider || '',
        attachments: []
      }))
  } catch (error) {
    console.error('加载金融产品数据失败:', error)
    // 网络错误时使用本地存储数据
    loadFromLocalStorage()
  }
}

// 从本地存储加载数据
const loadFromLocalStorage = () => {
  const loanData = localStorage.getItem('loanList')
  if (loanData) {
    loanList.value = JSON.parse(loanData)
  }
  
  const insuranceData = localStorage.getItem('insuranceList')
  if (insuranceData) {
    insuranceList.value = JSON.parse(insuranceData)
  }
  
  const financingData = localStorage.getItem('financingList')
  if (financingData) {
    financingList.value = JSON.parse(financingData)
  }
  
  // 如果本地存储也没有数据，使用模拟数据
  if (loanList.value.length === 0 && insuranceList.value.length === 0 && financingList.value.length === 0) {
    useMockData()
  }
}

// 使用模拟数据
const useMockData = () => {
  // 模拟贷款产品数据
  loanList.value = [
    {
      id: 1,
      name: '企业经营贷款',
      type: 'loan',
      amount: '100万',
      rate: '4.5%',
      term: '1年',
      conditions: '企业成立满2年，有稳定经营收入',
      requiredMaterials: '营业执照、财务报表、银行流水',
      provider: '中国工商银行',
      attachments: []
    },
    {
      id: 2,
      name: '设备抵押贷款',
      type: 'loan',
      amount: '50万',
      rate: '5.2%',
      term: '2年',
      conditions: '有可抵押的设备，企业经营良好',
      requiredMaterials: '设备购买发票、企业营业执照',
      provider: '中国建设银行',
      attachments: []
    }
  ]
  
  // 模拟保险产品数据
  insuranceList.value = [
    {
      id: 3,
      name: '企业财产保险',
      type: 'insurance',
      coverage: '500万',
      premium: '5000元/年',
      conditions: '企业正常经营，无重大安全隐患',
      requiredMaterials: '企业营业执照、财产清单',
      provider: '中国平安保险',
      attachments: []
    },
    {
      id: 4,
      name: '员工团体意外险',
      type: 'insurance',
      coverage: '100万/人',
      premium: '200元/人/年',
      conditions: '企业员工人数不少于5人',
      requiredMaterials: '员工名单、企业营业执照',
      provider: '太平洋保险',
      attachments: []
    }
  ]
  
  // 模拟融资产品数据
  financingList.value = [
    {
      id: 5,
      name: '股权融资',
      type: 'financing',
      amount: '2000万',
      equity: '10%',
      conditions: '企业估值不低于2亿，行业前景良好',
      requiredMaterials: '商业计划书、财务报表、估值报告',
      provider: '风险投资机构',
      attachments: []
    },
    {
      id: 6,
      name: '供应链融资',
      type: 'financing',
      amount: '500万',
      equity: '0%',
      conditions: '有稳定的供应链上下游关系',
      requiredMaterials: '采购合同、销售合同、财务报表',
      provider: '供应链金融平台',
      attachments: []
    }
  ]
}



// 显示新增贷款产品对话框
const showAddLoanDialog = () => {
  isEditLoan.value = false
  loanForm.value = {
    id: 0,
    name: '',
    type: 'bank',
    amount: '',
    rate: '',
    term: '',
    conditions: '',
    requiredMaterials: '',
    provider: '',
    attachments: []
  }
  loanDialogVisible.value = true
}

// 编辑贷款产品
const editLoan = (item: any) => {
  isEditLoan.value = true
  loanForm.value = { ...item }
  loanDialogVisible.value = true
}

// 删除贷款产品
const deleteLoan = (id: number, isDraft: boolean = false) => {
  ElMessageBox.confirm('确定要删除吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    if (isDraft) {
      const index = loanDrafts.value.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        loanDrafts.value.splice(index, 1)
        ElMessage.success('草稿删除成功')
      }
    } else {
      try {
        const token = localStorage.getItem('adminToken')
        const response = await fetch(`http://localhost:8000/api/backend-admin/finance/${id}/`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          ElMessage.success('删除成功')
          await loadProductData()
        } else {
          ElMessage.error('删除失败，请重试')
        }
      } catch (error) {
        console.error('删除贷款产品失败:', error)
        ElMessage.error('删除失败，请重试')
      }
    }
  })
}

// 发布贷款产品草稿
const publishLoanDraft = async (id: number) => {
  const index = loanDrafts.value.findIndex((item: any) => item.id === id)
  if (index !== -1) {
    const draft = loanDrafts.value[index]
    try {
      const url = 'http://localhost:8000/api/backend-admin/finance/'
      const token = localStorage.getItem('adminToken')
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title: draft.name,
          description: `${draft.conditions}\n${draft.requiredMaterials}`,
          type: 'loan',
          status: 'active',
          amount: draft.amount,
          rate: draft.rate,
          term: draft.term,
          provider: draft.provider,
          conditions: draft.conditions,
          required_materials: draft.requiredMaterials
        })
      })
      
      if (response.ok) {
        loanDrafts.value.splice(index, 1)
        ElMessage.success('发布成功')
        await loadProductData()
      } else {
        ElMessage.error('发布失败，请重试')
      }
    } catch (error) {
      console.error('发布贷款产品草稿失败:', error)
      ElMessage.error('发布失败，请重试')
    }
  }
}

// 保存贷款产品
const saveLoan = async () => {
  if (!loanFormRef.value) return
  await loanFormRef.value.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const url = isEditLoan.value 
          ? `http://localhost:8000/api/backend-admin/finance/${loanForm.value.id}/`
          : 'http://localhost:8000/api/backend-admin/finance/'
        
        const method = isEditLoan.value ? 'PUT' : 'POST'
        
        const token = localStorage.getItem('adminToken')
        const response = await fetch(url, {
          method,
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            title: loanForm.value.name,
            description: `${loanForm.value.conditions}\n${loanForm.value.requiredMaterials}`,
            type: 'loan',
            status: 'active',
            amount: loanForm.value.amount,
            rate: loanForm.value.rate,
            term: loanForm.value.term,
            provider: loanForm.value.provider,
            conditions: loanForm.value.conditions,
            required_materials: loanForm.value.requiredMaterials
          })
        })
        
        if (response.ok) {
          ElMessage.success(isEditLoan.value ? '编辑成功' : '发布成功')
          loanDialogVisible.value = false
          await loadProductData()
        } else {
          // API失败，使用本地存储
          saveLoanToLocalStorage()
        }
      } catch (error) {
        console.error('保存贷款产品失败:', error)
        // 网络错误，使用本地存储
        saveLoanToLocalStorage()
      }
    }
  })
}

// 保存到本地存储
const saveLoanToLocalStorage = () => {
  if (isEditLoan.value) {
    const index = loanList.value.findIndex((item: any) => item.id === loanForm.value.id)
    if (index !== -1) {
      loanList.value[index] = { ...loanForm.value }
      ElMessage.success('编辑成功（本地存储）')
    }
  } else {
    const newId = loanList.value.length > 0 ? Math.max(...loanList.value.map((item: any) => item.id)) + 1 : 1
    loanForm.value.id = newId
    loanList.value.push({ ...loanForm.value })
    ElMessage.success('发布成功（本地存储）')
  }
  localStorage.setItem('loanList', JSON.stringify(loanList.value))
  loanDialogVisible.value = false
}

// 保存贷款产品草稿
const saveLoanDraft = () => {
  if (isEditLoan.value) {
    const index = loanDrafts.value.findIndex((item: any) => item.id === loanForm.value.id)
    if (index !== -1) {
      loanDrafts.value[index] = { ...loanForm.value, isDraft: true }
      ElMessage.success('草稿已更新')
    } else {
      const newId = loanDrafts.value.length > 0 ? Math.max(...loanDrafts.value.map((item: any) => item.id)) + 1 : 1
      loanForm.value.id = newId
      loanDrafts.value.push({ ...loanForm.value, isDraft: true })
      ElMessage.success('草稿已保存')
    }
  } else {
    const newId = loanDrafts.value.length > 0 ? Math.max(...loanDrafts.value.map((item: any) => item.id)) + 1 : 1
    loanForm.value.id = newId
    loanDrafts.value.push({ ...loanForm.value, isDraft: true })
    ElMessage.success('草稿已保存')
  }
  loanDialogVisible.value = false
}

// 处理贷款产品文件上传
const handleLoanFileChange = (_file: any, fileList: any) => {
  loanForm.value.attachments = []
  fileList.forEach((f: any) => {
    loanForm.value.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除贷款产品文件
const removeLoanFile = (index: number) => {
  loanForm.value.attachments.splice(index, 1)
}

// 显示新增保险产品对话框
const showAddInsuranceDialog = () => {
  isEditInsurance.value = false
  insuranceForm.value = {
    id: 0,
    name: '',
    type: '',
    coverage: '',
    premium: '',
    conditions: '',
    requiredMaterials: '',
    provider: '',
    attachments: []
  }
  insuranceDialogVisible.value = true
}

// 编辑保险产品
const editInsurance = (item: any) => {
  isEditInsurance.value = true
  insuranceForm.value = { ...item }
  insuranceDialogVisible.value = true
}

// 删除保险产品
const deleteInsurance = (id: number, isDraft: boolean = false) => {
  ElMessageBox.confirm('确定要删除吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    if (isDraft) {
      const index = insuranceDrafts.value.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        insuranceDrafts.value.splice(index, 1)
        ElMessage.success('草稿删除成功')
      }
    } else {
      try {
        const token = localStorage.getItem('adminToken')
        const response = await fetch(`http://localhost:8000/api/backend-admin/finance/${id}/`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          ElMessage.success('删除成功')
          await loadProductData()
        } else {
          ElMessage.error('删除失败，请重试')
        }
      } catch (error) {
        console.error('删除保险产品失败:', error)
        ElMessage.error('删除失败，请重试')
      }
    }
  })
}

// 发布保险产品草稿
const publishInsuranceDraft = async (id: number) => {
  const index = insuranceDrafts.value.findIndex((item: any) => item.id === id)
  if (index !== -1) {
    const draft = insuranceDrafts.value[index]
    try {
      const url = 'http://localhost:8000/api/backend-admin/finance/'
      const token = localStorage.getItem('adminToken')
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title: draft.name,
          description: `${draft.conditions}\n${draft.requiredMaterials}`,
          type: 'insurance',
          status: 'active',
          coverage: draft.coverage,
          premium: draft.premium,
          provider: draft.provider,
          conditions: draft.conditions,
          required_materials: draft.requiredMaterials
        })
      })
      
      if (response.ok) {
        insuranceDrafts.value.splice(index, 1)
        ElMessage.success('发布成功')
        await loadProductData()
      } else {
        ElMessage.error('发布失败，请重试')
      }
    } catch (error) {
      console.error('发布保险产品草稿失败:', error)
      ElMessage.error('发布失败，请重试')
    }
  }
}

// 保存保险产品
const saveInsurance = async () => {
  if (!insuranceFormRef.value) return
  await insuranceFormRef.value.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const url = isEditInsurance.value 
          ? `http://localhost:8000/api/backend-admin/finance/${insuranceForm.value.id}/`
          : 'http://localhost:8000/api/backend-admin/finance/'
        
        const method = isEditInsurance.value ? 'PUT' : 'POST'
        
        const token = localStorage.getItem('adminToken')
        const response = await fetch(url, {
          method,
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            title: insuranceForm.value.name,
            description: `${insuranceForm.value.conditions}\n${insuranceForm.value.requiredMaterials}`,
            type: 'insurance',
            status: 'active',
            coverage: insuranceForm.value.coverage,
            premium: insuranceForm.value.premium,
            provider: insuranceForm.value.provider,
            conditions: insuranceForm.value.conditions,
            required_materials: insuranceForm.value.requiredMaterials
          })
        })
        
        if (response.ok) {
          ElMessage.success(isEditInsurance.value ? '编辑成功' : '发布成功')
          insuranceDialogVisible.value = false
          await loadProductData()
        } else {
          ElMessage.error('保存失败，请重试')
        }
      } catch (error) {
        console.error('保存保险产品失败:', error)
        ElMessage.error('保存失败，请重试')
      }
    }
  })
}

// 保存保险产品草稿
const saveInsuranceDraft = () => {
  if (isEditInsurance.value) {
    const index = insuranceDrafts.value.findIndex((item: any) => item.id === insuranceForm.value.id)
    if (index !== -1) {
      insuranceDrafts.value[index] = { ...insuranceForm.value, isDraft: true }
      ElMessage.success('草稿已更新')
    } else {
      const newId = insuranceDrafts.value.length > 0 ? Math.max(...insuranceDrafts.value.map((item: any) => item.id)) + 1 : 1
      insuranceForm.value.id = newId
      insuranceDrafts.value.push({ ...insuranceForm.value, isDraft: true })
      ElMessage.success('草稿已保存')
    }
  } else {
    const newId = insuranceDrafts.value.length > 0 ? Math.max(...insuranceDrafts.value.map((item: any) => item.id)) + 1 : 1
    insuranceForm.value.id = newId
    insuranceDrafts.value.push({ ...insuranceForm.value, isDraft: true })
    ElMessage.success('草稿已保存')
  }
  insuranceDialogVisible.value = false
}

// 处理保险产品文件上传
const handleInsuranceFileChange = (_file: any, fileList: any) => {
  insuranceForm.value.attachments = []
  fileList.forEach((f: any) => {
    insuranceForm.value.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除保险产品文件
const removeInsuranceFile = (index: number) => {
  insuranceForm.value.attachments.splice(index, 1)
}

// 显示新增融资产品对话框
const showAddFinancingDialog = () => {
  isEditFinancing.value = false
  financingForm.value = {
    id: 0,
    name: '',
    type: '',
    amount: '',
    equity: '',
    conditions: '',
    requiredMaterials: '',
    provider: '',
    attachments: []
  }
  financingDialogVisible.value = true
}

// 编辑融资产品
const editFinancing = (item: any) => {
  isEditFinancing.value = true
  financingForm.value = { ...item }
  financingDialogVisible.value = true
}

// 删除融资产品
const deleteFinancing = (id: number, isDraft: boolean = false) => {
  ElMessageBox.confirm('确定要删除吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    if (isDraft) {
      const index = financingDrafts.value.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        financingDrafts.value.splice(index, 1)
        ElMessage.success('草稿删除成功')
      }
    } else {
      try {
        const token = localStorage.getItem('adminToken')
        const response = await fetch(`http://localhost:8000/api/backend-admin/finance/${id}/`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          ElMessage.success('删除成功')
          await loadProductData()
        } else {
          ElMessage.error('删除失败，请重试')
        }
      } catch (error) {
        console.error('删除融资产品失败:', error)
        ElMessage.error('删除失败，请重试')
      }
    }
  })
}

// 发布融资产品草稿
const publishFinancingDraft = async (id: number) => {
  const index = financingDrafts.value.findIndex((item: any) => item.id === id)
  if (index !== -1) {
    const draft = financingDrafts.value[index]
    try {
      const url = 'http://localhost:8000/api/backend-admin/finance/'
      const token = localStorage.getItem('adminToken')
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title: draft.name,
          description: `${draft.conditions}\n${draft.requiredMaterials}`,
          type: 'financing',
          status: 'active',
          amount: draft.amount,
          equity: draft.equity,
          provider: draft.provider,
          conditions: draft.conditions,
          required_materials: draft.requiredMaterials
        })
      })
      
      if (response.ok) {
        financingDrafts.value.splice(index, 1)
        ElMessage.success('发布成功')
        await loadProductData()
      } else {
        ElMessage.error('发布失败，请重试')
      }
    } catch (error) {
      console.error('发布融资产品草稿失败:', error)
      ElMessage.error('发布失败，请重试')
    }
  }
}

// 保存融资产品
const saveFinancing = async () => {
  if (!financingFormRef.value) return
  await financingFormRef.value.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const url = isEditFinancing.value 
          ? `http://localhost:8000/api/backend-admin/finance/${financingForm.value.id}/`
          : 'http://localhost:8000/api/backend-admin/finance/'
        
        const method = isEditFinancing.value ? 'PUT' : 'POST'
        
        const token = localStorage.getItem('adminToken')
        const response = await fetch(url, {
          method,
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            title: financingForm.value.name,
            description: `${financingForm.value.conditions}\n${financingForm.value.requiredMaterials}`,
            type: 'financing',
            status: 'active',
            amount: financingForm.value.amount,
            equity: financingForm.value.equity,
            provider: financingForm.value.provider,
            conditions: financingForm.value.conditions,
            required_materials: financingForm.value.requiredMaterials
          })
        })
        
        if (response.ok) {
          ElMessage.success(isEditFinancing.value ? '编辑成功' : '发布成功')
          financingDialogVisible.value = false
          await loadProductData()
        } else {
          ElMessage.error('保存失败，请重试')
        }
      } catch (error) {
        console.error('保存融资产品失败:', error)
        ElMessage.error('保存失败，请重试')
      }
    }
  })
}

// 保存融资产品草稿
const saveFinancingDraft = () => {
  if (isEditFinancing.value) {
    const index = financingDrafts.value.findIndex((item: any) => item.id === financingForm.value.id)
    if (index !== -1) {
      financingDrafts.value[index] = { ...financingForm.value, isDraft: true }
      ElMessage.success('草稿已更新')
    } else {
      const newId = financingDrafts.value.length > 0 ? Math.max(...financingDrafts.value.map((item: any) => item.id)) + 1 : 1
      financingForm.value.id = newId
      financingDrafts.value.push({ ...financingForm.value, isDraft: true })
      ElMessage.success('草稿已保存')
    }
  } else {
    const newId = financingDrafts.value.length > 0 ? Math.max(...financingDrafts.value.map((item: any) => item.id)) + 1 : 1
    financingForm.value.id = newId
    financingDrafts.value.push({ ...financingForm.value, isDraft: true })
    ElMessage.success('草稿已保存')
  }
  financingDialogVisible.value = false
}

// 处理融资产品文件上传
const handleFinancingFileChange = (_file: any, fileList: any) => {
  financingForm.value.attachments = []
  fileList.forEach((f: any) => {
    financingForm.value.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除融资产品文件
const removeFinancingFile = (index: number) => {
  financingForm.value.attachments.splice(index, 1)
}

const getTypeLabel = (type: string) => {
  const typeMap: Record<string, string> = {
    'loan': '贷款产品',
    'insurance': '保险产品',
    'financing': '融资产品'
  }
  return typeMap[type] || type
}

const getTypeTagType = (type: string) => {
  const tagTypeMap: Record<string, string> = {
    'loan': 'primary',
    'insurance': 'success',
    'financing': 'warning'
  }
  return tagTypeMap[type] || 'info'
}

const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`
}

onMounted(() => {
  loadProductData()
})

onUnmounted(() => {
  // 清理函数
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

.finance-management {
  padding: 0;
}

.finance-management h3 {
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

.detail-content {
  max-height: 600px;
  overflow-y: auto;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}
</style>
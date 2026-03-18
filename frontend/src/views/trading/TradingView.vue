<template>
  <div class="trading-page">
    <el-tabs v-model="activeTab" type="border-card">
      <!-- 供应信息 -->
      <el-tab-pane label="供应信息" name="supply">
        <div class="tab-actions">
          <el-button type="primary" @click="showSupplyDialog = true">
            <el-icon><Plus /></el-icon> 发布供应
          </el-button>
          <el-input
            v-model="searchKeyword"
            placeholder="搜索商品名称"
            class="search-input"
            clearable
          >
            <template #prefix>
              <el-icon><Search /></el-icon>
            </template>
          </el-input>
        </div>

        <div class="filter-bar">
          <el-select v-model="filterCategory" placeholder="商品分类" clearable>
            <el-option label="原材料" value="raw" />
            <el-option label="设备" value="equipment" />
            <el-option label="成品" value="product" />
          </el-select>
          <el-select v-model="filterStatus" placeholder="商品状态" clearable>
            <el-option label="现货" value="spot" />
            <el-option label="期货" value="futures" />
            <el-option label="定制" value="custom" />
          </el-select>
        </div>

        <div class="product-list">
          <el-card v-for="item in supplyList" :key="item.id" class="product-card" @click="goToDetail(item.id)">
            <div class="product-header">
              <h4>{{ item.name }}</h4>
              <el-tag :type="item.status === '上架中' ? 'success' : 'info'"> {{ item.status }}</el-tag>
            </div>
            
            <div class="product-info">
              <p><strong>规格:</strong> {{ item.spec }}</p>
              <p><strong>价格:</strong> <span class="price">¥{{ item.price }} 元</span></p>
              <p><strong>库存:</strong> {{ item.stock }}</p>
              <p><strong>交货地:</strong> {{ item.deliveryLocation }}</p>
              <p><strong>付款方式:</strong> {{ item.paymentMethod }}</p>
              <p><strong>分类:</strong> {{ getCategoryLabel(item.category) }} | {{ getProductStatusLabel(item.productStatus) }}</p>
            </div>

            <div class="attachments" v-if="item.attachments?.length">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
            </div>

            <div class="product-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="contactSupplier(item)">
                联系洽谈
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 采购需求 -->
      <el-tab-pane label="采购需求" name="demand">
        <div class="tab-actions">
          <el-button type="primary" @click="showDemandDialog = true">
            <el-icon><Plus /></el-icon> 发布求购
          </el-button>
        </div>

        <div class="demand-list">
          <el-card v-for="item in demandList" :key="item.id" class="demand-card">
            <div class="demand-header">
              <div class="title-row">
                <h4>{{ item.productName }}</h4>
                <el-tag type="danger" v-if="item.urgent">加急</el-tag>
              </div>
              <span class="time">{{ item.publishTime }}</span>
            </div>

            <div class="demand-info">
              <p><strong>规格要求:</strong> {{ item.specRequirement }}</p>
              <p><strong>采购量:</strong> {{ item.quantity }}</p>
              <p><strong>期望价格:</strong> <span class="price">¥{{ item.expectedPrice }}</span></p>
              <p><strong>交货时间:</strong> {{ item.deliveryTime }}</p>
              <p v-if="item.description" class="description"><strong>详情:</strong> {{ item.description }}</p>
            </div>

            <div class="attachments" v-if="item.attachments?.length">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
            </div>

            <div class="demand-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click="contactBuyer(item)">
                联系洽谈
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 我的提交 -->
      <el-tab-pane label="我的提交" name="my-submissions">
        <div class="submission-tabs">
          <el-tabs v-model="submissionTab" type="border-card">
            <!-- 供应信息提交记录 -->
            <el-tab-pane label="供应信息" name="my-supply">
              <el-table :data="mySupplySubmissions" style="width: 100%">
                <el-table-column prop="name" label="商品名称" />
                <el-table-column label="商品分类" width="120">
                  <template #default="scope">
                    {{ getCategoryLabel(scope.row.category) }}
                  </template>
                </el-table-column>
                <el-table-column prop="price" label="价格" width="100" />
                <el-table-column prop="stock" label="库存" width="80" />
                <el-table-column prop="status" label="状态" width="100">
                  <template #default="scope">
                    <el-tag :type="getStatusType(scope.row.status)">
                      {{ scope.row.status }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="createTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.createTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removeMySupply(scope.row.id)" v-if="scope.row.status === '上架中'">
                      下架
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreMySupply(scope.row.id)" v-else-if="scope.row.status === '已下架'">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 采购需求提交记录 -->
            <el-tab-pane label="采购需求" name="my-demand">
              <el-table :data="myDemandSubmissions" style="width: 100%">
                <el-table-column prop="productName" label="商品需求" />
                <el-table-column prop="quantity" label="采购量" width="100" />
                <el-table-column prop="expectedPrice" label="期望价格" width="120" />
                <el-table-column prop="status" label="状态" width="100">
                  <template #default="scope">
                    <el-tag :type="getStatusType(scope.row.status)">
                      {{ scope.row.status }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="publishTime" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.publishTime) }}
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                  <template #default="scope">
                    <el-button type="danger" size="small" @click="removeMyDemand(scope.row.id)" v-if="scope.row.status === '已发布'">
                      下架
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreMyDemand(scope.row.id)" v-else-if="scope.row.status === '已下架'">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
          </el-tabs>
        </div>
      </el-tab-pane>
    </el-tabs>

    <!-- 发布供应对话框 -->
    <el-dialog v-model="showSupplyDialog" title="发布供应信息" width="600px">
      <el-form :model="supplyForm" label-width="100px">
        <el-form-item label="商品名称" required>
          <el-input v-model="supplyForm.name" placeholder="请输入商品名称" />
        </el-form-item>
        <el-form-item label="商品分类" required>
          <el-select v-model="supplyForm.category" placeholder="请选择分类">
            <el-option label="原材料" value="raw" />
            <el-option label="设备" value="equipment" />
            <el-option label="成品" value="product" />
          </el-select>
        </el-form-item>
        <el-form-item label="商品状态" required>
          <el-select v-model="supplyForm.productStatus" placeholder="请选择状态">
            <el-option label="现货" value="spot" />
            <el-option label="期货" value="futures" />
            <el-option label="定制" value="custom" />
          </el-select>
        </el-form-item>
        <el-form-item label="规格" required>
          <el-input v-model="supplyForm.spec" placeholder="请输入规格" />
        </el-form-item>
        <el-form-item label="价格" required>
          <div class="input-with-unit">
            <el-input-number v-model="supplyForm.price" :min="0" :precision="2" />
            <span class="unit">元</span>
          </div>
        </el-form-item>
        <el-form-item label="库存" required>
          <el-input-number v-model="supplyForm.stock" :min="0" />
        </el-form-item>
        <el-form-item label="交货地" required>
          <el-input v-model="supplyForm.deliveryLocation" placeholder="请输入交货地" />
        </el-form-item>
        <el-form-item label="付款方式" required>
          <el-input v-model="supplyForm.paymentMethod" placeholder="请输入付款方式" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="supplyForm.contactName" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="supplyForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情公告">
          <el-input v-model="supplyForm.description" type="textarea" rows="4" placeholder="请输入商品详情" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleSupplyFileChange"
            :show-file-list="false"
          >
            <el-button type="primary">点击上传</el-button>
          </el-upload>
          <div class="file-list" v-if="supplyForm.attachments.length">
            <el-tag v-for="(file, index) in supplyForm.attachments" :key="index" closable @close="removeSupplyFile(index)" class="file-tag">
              <el-icon><Document /></el-icon>
              <span>{{ file.name }}</span>
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showSupplyDialog = false">取消</el-button>
        <el-button type="primary" @click="submitSupply">提交审核</el-button>
      </template>
    </el-dialog>

    <!-- 发布求购对话框 -->
    <el-dialog v-model="showDemandDialog" title="发布采购需求" width="600px">
      <el-form :model="demandForm" label-width="100px">
        <el-form-item label="商品需求" required>
          <el-input v-model="demandForm.productName" placeholder="请输入商品需求" />
        </el-form-item>
        <el-form-item label="规格要求" required>
          <el-input v-model="demandForm.specRequirement" type="textarea" rows="3" placeholder="请输入规格要求" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="demandForm.contactName" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="demandForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="采购量" required>
          <el-input v-model="demandForm.quantity" placeholder="请输入采购量" />
        </el-form-item>
        <el-form-item label="期望价格" required>
          <div class="input-with-unit">
            <el-input-number v-model="demandForm.expectedPrice" :min="0" :precision="2" />
            <span class="unit">元</span>
          </div>
        </el-form-item>
        <el-form-item label="交货时间" required>
          <el-date-picker v-model="demandForm.deliveryTime" type="date" placeholder="选择交货时间" />
        </el-form-item>
        <el-form-item label="紧急标识">
          <el-switch v-model="demandForm.urgent" active-text="加急" />
        </el-form-item>
        <el-form-item label="详情公告">
          <el-input v-model="demandForm.description" type="textarea" rows="4" placeholder="请输入采购需求详情" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleDemandFileChange"
            :show-file-list="false"
          >
            <el-button type="primary">点击上传</el-button>
          </el-upload>
          <div class="file-list" v-if="demandForm.attachments.length">
            <el-tag v-for="(file, index) in demandForm.attachments" :key="index" closable @close="removeDemandFile(index)" class="file-tag">
              <el-icon><Document /></el-icon>
              <span>{{ file.name }}</span>
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showDemandDialog = false">取消</el-button>
        <el-button type="primary" @click="submitDemand">提交审核</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

// 类型定义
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

interface DemandItem {
  id: number
  productName: string
  specRequirement: string
  quantity: string
  expectedPrice: string
  deliveryTime: string
  urgent: boolean
  companyName: string
  contactName: string
  contactPhone: string
  publishTime: string
  description?: string
  attachments: Attachment[]
}

const activeTab = ref('supply')
const searchKeyword = ref('')
const filterCategory = ref('')
const filterStatus = ref('')
const showSupplyDialog = ref(false)
const showDemandDialog = ref(false)
const submissionTab = ref('my-supply')
const mySupplySubmissions = ref<any[]>([])
const myDemandSubmissions = ref<any[]>([])
const router = useRouter()

// 跳转到商品详情页面
const goToDetail = (id: number) => {
  router.push(`/platform/trading/supply/${id}`)
}

// 模拟供应数据
const supplyList = ref<SupplyItem[]>([
  {
    id: 1,
    name: '优质钢材 Q235B',
    spec: 'Φ20mm',
    price: '3850.00',
    stock: '500吨',
    deliveryLocation: '上海市宝山区',
    paymentMethod: '货到付款',
    category: '原材料',
    productStatus: '现货',
    status: '上架中',
    companyName: '某某钢铁有限公司',
    attachments: []
  },
  {
    id: 2,
    name: '数控机床 CK6140',
    spec: '加工直径400mm',
    price: '128000.00',
    stock: '3台',
    deliveryLocation: '江苏省苏州市',
    paymentMethod: '预付30%，验收后付尾款',
    category: '设备',
    productStatus: '现货',
    status: '上架中',
    companyName: '某某机械厂',
    attachments: [{ name: '设备参数.pdf', url: '#' }]
  }
])

// 模拟需求数据
const demandList = ref<DemandItem[]>([
  {
    id: 1,
    productName: '采购不锈钢板材 304',
    specRequirement: '厚度2mm，宽度1220mm',
    quantity: '50吨',
    expectedPrice: '18000.00',
    deliveryTime: '2024-03-15',
    urgent: true,
    companyName: '某某制造有限公司',
    publishTime: '2024-01-20',
    attachments: []
  },
  {
    id: 2,
    productName: '求购工业润滑油',
    specRequirement: '46#液压油，200L/桶',
    quantity: '100桶',
    expectedPrice: '280.00',
    deliveryTime: '2024-02-28',
    urgent: false,
    companyName: '某某设备维护公司',
    publishTime: '2024-01-19',
    attachments: []
  }
])

const supplyForm = reactive({
  name: '',
  category: '',
  productStatus: '',
  spec: '',
  price: 0,
  stock: 0,
  deliveryLocation: '',
  paymentMethod: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: [] as Attachment[]
})

const demandForm = reactive({
  productName: '',
  specRequirement: '',
  contactName: '',
  contactPhone: '',
  quantity: '',
  expectedPrice: 0,
  deliveryTime: '',
  urgent: false,
  description: '',
  attachments: [] as Attachment[]
})

// 处理供应文件上传
const handleSupplyFileChange = (file: any, fileList: any) => {
  // 只保留最新选择的文件，避免重复
  supplyForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    supplyForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 处理求购文件上传
const handleDemandFileChange = (file: any, fileList: any) => {
  // 只保留最新选择的文件，避免重复
  demandForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    demandForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除供应文件
const removeSupplyFile = (index: number) => {
  supplyForm.attachments.splice(index, 1)
}

// 删除求购文件
const removeDemandFile = (index: number) => {
  demandForm.attachments.splice(index, 1)
}

// 提交供应审核
const submitSupply = () => {
  ElMessage.success('供应信息已提交审核，等待管理员审核通过后发布')
  showSupplyDialog.value = false
  // 这里可以添加保存到localStorage的逻辑
  const pendingSupplies = JSON.parse(localStorage.getItem('pendingSupplies') || '[]')
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  pendingSupplies.push({
    ...supplyForm,
    id: Date.now(),
    companyName: companyName,
    status: '待审核',
    createTime: new Date().toISOString()
  })
  localStorage.setItem('pendingSupplies', JSON.stringify(pendingSupplies))
  // 重置表单
  Object.assign(supplyForm, {
    name: '',
    category: '',
    productStatus: '',
    spec: '',
    price: 0,
    stock: 0,
    deliveryLocation: '',
    paymentMethod: '',
    contactName: '',
    contactPhone: '',
    description: '',
    attachments: []
  })
}

// 提交求购审核
const submitDemand = () => {
  ElMessage.success('采购需求已提交审核，等待管理员审核通过后发布')
  showDemandDialog.value = false
  // 这里可以添加保存到localStorage的逻辑
  const pendingDemands = JSON.parse(localStorage.getItem('pendingDemands') || '[]')
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  pendingDemands.push({
    ...demandForm,
    id: Date.now(),
    companyName: companyName,
    publishTime: new Date().toISOString(),
    status: '待审核'
  })
  localStorage.setItem('pendingDemands', JSON.stringify(pendingDemands))
  // 重置表单
  Object.assign(demandForm, {
    productName: '',
    specRequirement: '',
    contactName: '',
    contactPhone: '',
    quantity: '',
    expectedPrice: 0,
    deliveryTime: '',
    urgent: false,
    attachments: []
  })
}

const contactSupplier = (item: any) => {
  // 获取用户信息
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  const contactName = userInfo ? JSON.parse(userInfo).contact_name || '联系人' : '联系人'
  const contactPhone = userInfo ? JSON.parse(userInfo).contact_phone || '联系电话' : '联系电话'
  
  // 保存洽谈信息到localStorage
  const contactInfo = localStorage.getItem('contactInfo')
  const contacts = contactInfo ? JSON.parse(contactInfo) : []
  
  contacts.push({
    activityId: item.id,
    activityTitle: item.name,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'supply'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交洽谈请求，我们将尽快与您联系')
}

const contactBuyer = (item: any) => {
  // 获取用户信息
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  const contactName = userInfo ? JSON.parse(userInfo).contact_name || '联系人' : '联系人'
  const contactPhone = userInfo ? JSON.parse(userInfo).contact_phone || '联系电话' : '联系电话'
  
  // 保存洽谈信息到localStorage
  const contactInfo = localStorage.getItem('contactInfo')
  const contacts = contactInfo ? JSON.parse(contactInfo) : []
  
  contacts.push({
    activityId: item.id,
    activityTitle: item.productName,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'demand'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交洽谈请求，我们将尽快与您联系')
}

// 下架我的供应信息
const removeMySupply = (id: number) => {
  // 从供应列表中移除
  const supplyData = localStorage.getItem('supplyList')
  if (supplyData) {
    const supplyList = JSON.parse(supplyData)
    const index = supplyList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要下架的商品
      const removedSupply = supplyList[index]
      // 从已发布列表中移除
      const updatedSupplyList = supplyList.filter((item: any) => item.id !== id)
      localStorage.setItem('supplyList', JSON.stringify(updatedSupplyList))
      // 添加到已下架列表
      const removedSupplyData = localStorage.getItem('removedSupplyList')
      const removedSupplies = removedSupplyData ? JSON.parse(removedSupplyData) : []
      removedSupplies.push(removedSupply)
      localStorage.setItem('removedSupplyList', JSON.stringify(removedSupplies))
      ElMessage.success('供应信息已下架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 下架我的采购需求
const removeMyDemand = (id: number) => {
  // 从需求列表中移除
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    const demandList = JSON.parse(demandData)
    const index = demandList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要下架的采购需求
      const removedDemand = demandList[index]
      // 从已发布列表中移除
      const updatedDemandList = demandList.filter((item: any) => item.id !== id)
      localStorage.setItem('demandList', JSON.stringify(updatedDemandList))
      // 添加到已下架列表
      const removedDemandData = localStorage.getItem('removedDemandList')
      const removedDemands = removedDemandData ? JSON.parse(removedDemandData) : []
      removedDemands.push(removedDemand)
      localStorage.setItem('removedDemandList', JSON.stringify(removedDemands))
      ElMessage.success('采购需求已下架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 上架我的供应信息
const restoreMySupply = (id: number) => {
  // 从已下架列表中移除
  const removedSupplyData = localStorage.getItem('removedSupplyList')
  if (removedSupplyData) {
    const removedSupplies = JSON.parse(removedSupplyData)
    const index = removedSupplies.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要上架的商品
      const restoredSupply = removedSupplies[index]
      // 从已下架列表中移除
      const updatedRemovedSupplies = removedSupplies.filter((item: any) => item.id !== id)
      localStorage.setItem('removedSupplyList', JSON.stringify(updatedRemovedSupplies))
      // 添加到已发布列表
      const supplyData = localStorage.getItem('supplyList')
      const supplyList = supplyData ? JSON.parse(supplyData) : []
      supplyList.push(restoredSupply)
      localStorage.setItem('supplyList', JSON.stringify(supplyList))
      ElMessage.success('供应信息已上架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 上架我的采购需求
const restoreMyDemand = (id: number) => {
  // 从已下架列表中移除
  const removedDemandData = localStorage.getItem('removedDemandList')
  if (removedDemandData) {
    const removedDemands = JSON.parse(removedDemandData)
    const index = removedDemands.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要上架的采购需求
      const restoredDemand = removedDemands[index]
      // 从已下架列表中移除
      const updatedRemovedDemands = removedDemands.filter((item: any) => item.id !== id)
      localStorage.setItem('removedDemandList', JSON.stringify(updatedRemovedDemands))
      // 添加到已发布列表
      const demandData = localStorage.getItem('demandList')
      const demandList = demandData ? JSON.parse(demandData) : []
      demandList.push(restoredDemand)
      localStorage.setItem('demandList', JSON.stringify(demandList))
      ElMessage.success('采购需求已上架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 加载数据
const loadData = () => {
  // 加载供应信息
  const supplyData = localStorage.getItem('supplyList')
  if (supplyData) {
    supplyList.value = JSON.parse(supplyData)
  }
  
  // 加载采购需求
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    demandList.value = JSON.parse(demandData)
  }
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

// 加载我的提交记录
const loadMySubmissions = () => {
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  // 加载待审核的供应信息
  const pendingSupplyData = localStorage.getItem('pendingSupplies')
  if (pendingSupplyData) {
    const pendingSupplies = JSON.parse(pendingSupplyData)
    mySupplySubmissions.value = pendingSupplies.filter((item: any) => item.companyName === companyName)
  }
  
  // 加载已发布的供应信息
  const supplyData = localStorage.getItem('supplyList')
  if (supplyData) {
    const supplies = JSON.parse(supplyData)
    const publishedSupplies = supplies.filter((item: any) => item.companyName === companyName)
    mySupplySubmissions.value = [...mySupplySubmissions.value, ...publishedSupplies]
  }
  
  // 加载已下架的供应信息
  const removedSupplyData = localStorage.getItem('removedSupplyList')
  if (removedSupplyData) {
    const removedSupplies = JSON.parse(removedSupplyData)
    const userRemovedSupplies = removedSupplies.filter((item: any) => item.companyName === companyName)
    // 标记为已下架状态
    userRemovedSupplies.forEach((item: any) => {
      item.status = '已下架'
    })
    mySupplySubmissions.value = [...mySupplySubmissions.value, ...userRemovedSupplies]
  }
  
  // 加载待审核的采购需求
  const pendingDemandData = localStorage.getItem('pendingDemands')
  if (pendingDemandData) {
    const pendingDemands = JSON.parse(pendingDemandData)
    myDemandSubmissions.value = pendingDemands.filter((item: any) => item.companyName === companyName)
  }
  
  // 加载已发布的采购需求
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    const demands = JSON.parse(demandData)
    const publishedDemands = demands.filter((item: any) => item.companyName === companyName)
    myDemandSubmissions.value = [...myDemandSubmissions.value, ...publishedDemands]
  }
  
  // 加载已下架的采购需求
  const removedDemandData = localStorage.getItem('removedDemandList')
  if (removedDemandData) {
    const removedDemands = JSON.parse(removedDemandData)
    const userRemovedDemands = removedDemands.filter((item: any) => item.companyName === companyName)
    // 标记为已下架状态
    userRemovedDemands.forEach((item: any) => {
      item.status = '已下架'
    })
    myDemandSubmissions.value = [...myDemandSubmissions.value, ...userRemovedDemands]
  }
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`
}

// 获取状态类型
const getStatusType = (status: string) => {
  if (status === '待审核') return 'warning'
  if (status === '上架中' || status === '已发布') return 'success'
  return 'danger'
}

// 组件挂载时加载数据
onMounted(() => {
  loadData()
  loadMySubmissions()
  // 每隔5秒刷新一次数据
  setInterval(() => {
    loadData()
    loadMySubmissions()
  }, 5000)
})
</script>

<style scoped>
.trading-page {
  padding: 20px;
}

.tab-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.search-input {
  width: 300px;
}

.filter-bar {
  margin-bottom: 20px;
  display: flex;
  gap: 15px;
}

.product-list, .demand-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 20px;
}

.product-card, .demand-card {
  transition: transform 0.3s;
  display: flex;
  flex-direction: column;
  height: 100%;
}

.product-card .el-card__body,
.demand-card .el-card__body {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.product-card .product-footer,
.demand-card .demand-footer {
  margin-top: auto;
}

.product-card:hover, .demand-card:hover {
  transform: translateY(-5px);
}

.product-header, .demand-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.product-header h4, .demand-header h4 {
  font-size: 18px;
  color: #303133;
}

.title-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.time {
  color: #909399;
  font-size: 14px;
}

.product-info, .demand-info {
  margin: 15px 0;
}

.product-info p, .demand-info p {
  margin-bottom: 8px;
  color: #606266;
}

.price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
}

.attachments {
  margin: 15px 0;
}

.attachments .el-link {
  margin-right: 15px;
}

.product-footer, .demand-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 15px;
  padding-top: 15px;
  border-top: 1px solid #ebeef5;
}

.company {
  color: #409EFF;
  font-size: 14px;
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
  max-width: 250px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-tag:hover {
  background-color: #e6f7ff;
  border-color: #91d5ff;
  color: #1890ff;
}

.input-with-unit {
  display: flex;
  align-items: center;
  gap: 10px;
}

.unit {
  font-size: 14px;
  color: #606266;
  white-space: nowrap;
}
</style>

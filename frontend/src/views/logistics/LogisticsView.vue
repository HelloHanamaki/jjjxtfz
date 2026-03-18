<!-- D:\biancheng\industry-platform\frontend\src\views\logistics\LogisticsView.vue -->
<template>
  <div class="logistics-page">
    <el-tabs v-model="activeTab" type="border-card">
      <!-- 物流发布 -->
      <el-tab-pane label="物流服务" name="logistics">
        <div class="tab-actions">
          <el-button type="primary" @click="showLogisticsDialog = true">
            <el-icon><Plus /></el-icon> 发布物流
          </el-button>
        </div>

        <div class="logistics-list">
          <el-card v-for="item in logisticsList" :key="item.id" class="logistics-card" @click="goToDetail('logistics', item.id)">
            <div class="card-header">
              <h4>{{ item.route }}</h4>
              <el-tag type="success" v-if="item.status === 'available'">可接单</el-tag>
              <el-tag type="info" v-else>已接满</el-tag>
            </div>
            
            <div class="logistics-info">
              <p><strong>车型:</strong> {{ item.vehicleType }}</p>
              <p><strong>载重:</strong> {{ item.loadCapacity }}</p>
              <p><strong>可发车时间:</strong> {{ item.dispatchTime }}</p>
              <p><strong>报价:</strong> <span class="price">{{ item.price }}</span></p>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="contactLogistics(item)">
                预约服务
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 仓储服务 -->
      <el-tab-pane label="仓储服务" name="storage">
        <div class="tab-actions">
          <el-button type="primary" @click="showStorageDialog = true">
            <el-icon><Plus /></el-icon> 发布仓库
          </el-button>
        </div>

        <div class="storage-list">
          <el-card v-for="item in storageList" :key="item.id" class="storage-card" @click="goToDetail('storage', item.id)">
            <div class="card-header">
              <h4>{{ item.location }}</h4>
              <el-tag type="success" v-if="item.status === 'available'">可使用</el-tag>
              <el-tag type="info" v-else>已租满</el-tag>
            </div>
            
            <div class="storage-info">
              <p><strong>面积:</strong> {{ item.area }}</p>
              <p><strong>租金:</strong> <span class="price">{{ item.rent }}</span></p>
              <p><strong>配套设施:</strong> {{ item.facilities }}</p>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="reserveStorage(item)">
                在线预约
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 物流需求 -->
      <el-tab-pane label="物流需求" name="demand">
        <div class="tab-actions">
          <el-button type="primary" @click="showDemandDialog = true">
            <el-icon><Plus /></el-icon> 发布需求
          </el-button>
        </div>

        <div class="demand-list">
          <el-card v-for="item in demandList" :key="item.id" class="demand-card" @click="goToDetail('demand', item.id)">
            <div class="card-header">
              <h4>{{ item.goodsType }}</h4>
              <el-tag type="danger" v-if="item.urgent">加急</el-tag>
            </div>
            
            <div class="demand-info">
              <p><strong>重量/体积:</strong> {{ item.weightVolume }}</p>
              <p><strong>装货地:</strong> {{ item.loadingPlace }}</p>
              <p><strong>卸货地:</strong> {{ item.unloadingPlace }}</p>
              <p><strong>期望运费:</strong> <span class="price">{{ item.expectedFreight }}</span></p>
              <p><strong>特殊要求:</strong> {{ item.specialRequirements }}</p>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="contactDemander(item)">
                承接需求
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 我的提交 -->
      <el-tab-pane label="我的提交" name="my-submissions">
        <el-tabs v-model="activeSubmissionTab" type="card">
          <el-tab-pane label="物流服务" name="my-logistics">
            <el-table :data="myLogisticsSubmissions" style="width: 100%">
              <el-table-column prop="route" label="线路" width="180" />
              <el-table-column prop="vehicleType" label="车型" width="120" />
              <el-table-column prop="price" label="报价" width="100" />
              <el-table-column prop="status" label="状态" width="100">
                <template #default="scope">
                  <el-tag v-if="scope.row.status === 'pending'" type="warning">待审核</el-tag>
                  <el-tag v-else-if="scope.row.status === 'published'" type="success">已发布</el-tag>
                  <el-tag v-else-if="scope.row.status === 'rejected'" type="danger">已拒绝</el-tag>
                  <el-tag v-else-if="scope.row.status === 'removed'" type="info">已下架</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="createTime" label="提交时间" width="180">
                <template #default="scope">
                  {{ formatDate(scope.row.createTime) }}
                </template>
              </el-table-column>
              <el-table-column label="操作" width="100" fixed="right">
                <template #default="scope">
                  <el-button v-if="scope.row.status === 'published'" type="danger" size="small" @click="removeMyLogistics(scope.row.id)">
                    下架
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
          <el-tab-pane label="仓储服务" name="my-storage">
            <el-table :data="myStorageSubmissions" style="width: 100%">
              <el-table-column prop="location" label="仓库位置" width="180" />
              <el-table-column prop="area" label="面积" width="100" />
              <el-table-column prop="rent" label="租金" width="100" />
              <el-table-column prop="status" label="状态" width="100">
                <template #default="scope">
                  <el-tag v-if="scope.row.status === 'pending'" type="warning">待审核</el-tag>
                  <el-tag v-else-if="scope.row.status === 'published'" type="success">已发布</el-tag>
                  <el-tag v-else-if="scope.row.status === 'rejected'" type="danger">已拒绝</el-tag>
                  <el-tag v-else-if="scope.row.status === 'removed'" type="info">已下架</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="createTime" label="提交时间" width="180">
                <template #default="scope">
                  {{ formatDate(scope.row.createTime) }}
                </template>
              </el-table-column>
              <el-table-column label="操作" width="100" fixed="right">
                <template #default="scope">
                  <el-button v-if="scope.row.status === 'published'" type="danger" size="small" @click="removeMyStorage(scope.row.id)">
                    下架
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
          <el-tab-pane label="物流需求" name="my-demand">
            <el-table :data="myDemandSubmissions" style="width: 100%">
              <el-table-column prop="goodsType" label="货物类型" width="120" />
              <el-table-column prop="loadingPlace" label="装货地" width="150" />
              <el-table-column prop="unloadingPlace" label="卸货地" width="150" />
              <el-table-column prop="expectedFreight" label="期望运费" width="100" />
              <el-table-column prop="status" label="状态" width="100">
                <template #default="scope">
                  <el-tag v-if="scope.row.status === 'pending'" type="warning">待审核</el-tag>
                  <el-tag v-else-if="scope.row.status === 'published'" type="success">已发布</el-tag>
                  <el-tag v-else-if="scope.row.status === 'rejected'" type="danger">已拒绝</el-tag>
                  <el-tag v-else-if="scope.row.status === 'removed'" type="info">已下架</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="createTime" label="提交时间" width="180">
                <template #default="scope">
                  {{ formatDate(scope.row.createTime) }}
                </template>
              </el-table-column>
              <el-table-column label="操作" width="100" fixed="right">
                <template #default="scope">
                  <el-button v-if="scope.row.status === 'published'" type="danger" size="small" @click="removeMyDemand(scope.row.id)">
                    下架
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-tab-pane>
        </el-tabs>
      </el-tab-pane>
    </el-tabs>

    <!-- 发布物流对话框 -->
    <el-dialog v-model="showLogisticsDialog" title="提交物流服务审核" width="600px">
      <el-form :model="logisticsForm" label-width="100px">
        <el-form-item label="线路" required>
          <el-input v-model="logisticsForm.route" placeholder="请输入起点-终点" />
        </el-form-item>
        <el-form-item label="车型" required>
          <el-input v-model="logisticsForm.vehicleType" placeholder="请输入车型" />
        </el-form-item>
        <el-form-item label="载重" required>
          <el-input v-model="logisticsForm.loadCapacity" placeholder="请输入载重" />
        </el-form-item>
        <el-form-item label="可发车时间" required>
          <el-date-picker v-model="logisticsForm.dispatchTime" type="date" placeholder="选择时间" />
        </el-form-item>
        <el-form-item label="报价" required>
          <el-input v-model="logisticsForm.price" placeholder="请输入报价" />
        </el-form-item>
        <el-form-item label="公司名称" required>
          <el-input v-model="logisticsForm.companyName" placeholder="请输入公司名称" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="logisticsForm.contactName" placeholder="请输入联系人" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="logisticsForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情">
          <el-input v-model="logisticsForm.description" type="textarea" rows="3" placeholder="请输入详细信息" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            class="upload-demo"
            action="#"
            :on-change="handleLogisticsFileChange"
            :auto-upload="false"
            multiple
            :limit="5"
            :on-exceed="handleExceed"
          >
            <el-button type="primary">
              <el-icon><Upload /></el-icon> 上传附件
            </el-button>
            <template #tip>
              <div class="el-upload__tip">
                最多上传5个文件，支持jpg/png/doc/docx/pdf格式
              </div>
            </template>
          </el-upload>
          <div v-if="logisticsForm.attachments && logisticsForm.attachments.length > 0" class="attachment-list">
            <el-tag
              v-for="(file, index) in logisticsForm.attachments"
              :key="index"
              closable
              @close="removeLogisticsAttachment(index)"
            >
              {{ file.name }}
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showLogisticsDialog = false">取消</el-button>
        <el-button type="primary" @click="submitLogistics">提交审核</el-button>
      </template>
    </el-dialog>

    <!-- 发布仓库对话框 -->
    <el-dialog v-model="showStorageDialog" title="提交仓储服务审核" width="600px">
      <el-form :model="storageForm" label-width="100px">
        <el-form-item label="仓库位置" required>
          <el-input v-model="storageForm.location" placeholder="请输入仓库位置" />
        </el-form-item>
        <el-form-item label="面积" required>
          <el-input v-model="storageForm.area" placeholder="请输入面积" />
        </el-form-item>
        <el-form-item label="租金" required>
          <el-input v-model="storageForm.rent" placeholder="请输入租金" />
        </el-form-item>
        <el-form-item label="配套设施" required>
          <el-input v-model="storageForm.facilities" placeholder="请输入配套设施" />
        </el-form-item>
        <el-form-item label="公司名称" required>
          <el-input v-model="storageForm.companyName" placeholder="请输入公司名称" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="storageForm.contactName" placeholder="请输入联系人" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="storageForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情">
          <el-input v-model="storageForm.description" type="textarea" rows="3" placeholder="请输入详细信息" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            class="upload-demo"
            action="#"
            :on-change="handleStorageFileChange"
            :auto-upload="false"
            multiple
            :limit="5"
            :on-exceed="handleExceed"
          >
            <el-button type="primary">
              <el-icon><Upload /></el-icon> 上传附件
            </el-button>
            <template #tip>
              <div class="el-upload__tip">
                最多上传5个文件，支持jpg/png/doc/docx/pdf格式
              </div>
            </template>
          </el-upload>
          <div v-if="storageForm.attachments && storageForm.attachments.length > 0" class="attachment-list">
            <el-tag
              v-for="(file, index) in storageForm.attachments"
              :key="index"
              closable
              @close="removeStorageAttachment(index)"
            >
              {{ file.name }}
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showStorageDialog = false">取消</el-button>
        <el-button type="primary" @click="submitStorage">提交审核</el-button>
      </template>
    </el-dialog>

    <!-- 发布需求对话框 -->
    <el-dialog v-model="showDemandDialog" title="提交物流需求审核" width="600px">
      <el-form :model="demandForm" label-width="100px">
        <el-form-item label="货物类型" required>
          <el-input v-model="demandForm.goodsType" placeholder="请输入货物类型" />
        </el-form-item>
        <el-form-item label="重量/体积" required>
          <el-input v-model="demandForm.weightVolume" placeholder="请输入重量/体积" />
        </el-form-item>
        <el-form-item label="装货地" required>
          <el-input v-model="demandForm.loadingPlace" placeholder="请输入装货地" />
        </el-form-item>
        <el-form-item label="卸货地" required>
          <el-input v-model="demandForm.unloadingPlace" placeholder="请输入卸货地" />
        </el-form-item>
        <el-form-item label="期望运费" required>
          <el-input v-model="demandForm.expectedFreight" placeholder="请输入期望运费" />
        </el-form-item>
        <el-form-item label="紧急程度">
          <el-switch v-model="demandForm.urgent" active-text="加急" />
        </el-form-item>
        <el-form-item label="特殊要求">
          <el-input v-model="demandForm.specialRequirements" type="textarea" rows="3" placeholder="请输入特殊要求" />
        </el-form-item>
        <el-form-item label="公司名称" required>
          <el-input v-model="demandForm.companyName" placeholder="请输入公司名称" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="demandForm.contactName" placeholder="请输入联系人" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="demandForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情">
          <el-input v-model="demandForm.description" type="textarea" rows="3" placeholder="请输入详细信息" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            class="upload-demo"
            action="#"
            :on-change="handleDemandFileChange"
            :auto-upload="false"
            multiple
            :limit="5"
            :on-exceed="handleExceed"
          >
            <el-button type="primary">
              <el-icon><Upload /></el-icon> 上传附件
            </el-button>
            <template #tip>
              <div class="el-upload__tip">
                最多上传5个文件，支持jpg/png/doc/docx/pdf格式
              </div>
            </template>
          </el-upload>
          <div v-if="demandForm.attachments && demandForm.attachments.length > 0" class="attachment-list">
            <el-tag
              v-for="(file, index) in demandForm.attachments"
              :key="index"
              closable
              @close="removeDemandAttachment(index)"
            >
              {{ file.name }}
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
import { ElMessage, ElIcon } from 'element-plus'
import { Upload, Plus } from '@element-plus/icons-vue'

const router = useRouter()

// 跳转到详情页面
const goToDetail = (type: string, id: number) => {
  router.push(`/platform/logistics/${type}/${id}`)
}

const activeTab = ref('logistics')
const activeSubmissionTab = ref('my-logistics')
const showLogisticsDialog = ref(false)
const showStorageDialog = ref(false)
const showDemandDialog = ref(false)

// 模拟物流数据
const logisticsList = ref([
  {
    id: 1,
    route: '上海-北京',
    vehicleType: '13米半挂车',
    loadCapacity: '30吨',
    dispatchTime: '2024-02-10',
    price: '5000元/车',
    status: 'available',
    companyName: '某某物流有限公司'
  },
  {
    id: 2,
    route: '广州-成都',
    vehicleType: '9.6米厢式货车',
    loadCapacity: '15吨',
    dispatchTime: '2024-02-15',
    price: '3500元/车',
    status: 'available',
    companyName: '某某运输公司'
  }
])

// 模拟仓储数据
const storageList = ref([
  {
    id: 1,
    location: '上海市嘉定区安亭镇',
    area: '5000平方米',
    rent: '25元/平方米/月',
    facilities: '冷库、装卸平台、监控系统',
    status: 'available',
    companyName: '某某仓储有限公司'
  },
  {
    id: 2,
    location: '江苏省苏州市昆山市',
    area: '3000平方米',
    rent: '20元/平方米/月',
    facilities: '普通仓库、叉车、安防系统',
    status: 'available',
    companyName: '某某物流园'
  }
])

// 模拟需求数据
const demandList = ref([
  {
    id: 1,
    goodsType: '电子产品',
    weightVolume: '5吨/20立方米',
    loadingPlace: '深圳市宝安区',
    unloadingPlace: '上海市浦东新区',
    expectedFreight: '4000元',
    urgent: true,
    specialRequirements: '需要防潮包装',
    companyName: '某某电子科技有限公司'
  }
])

// 我的提交数据
const myLogisticsSubmissions = ref<any[]>([])
const myStorageSubmissions = ref<any[]>([])
const myDemandSubmissions = ref<any[]>([])

const logisticsForm = reactive({
  route: '',
  vehicleType: '',
  loadCapacity: '',
  dispatchTime: '',
  price: '',
  companyName: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: []
})

const storageForm = reactive({
  location: '',
  area: '',
  rent: '',
  facilities: '',
  companyName: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: []
})

const demandForm = reactive({
  goodsType: '',
  weightVolume: '',
  loadingPlace: '',
  unloadingPlace: '',
  expectedFreight: '',
  urgent: false,
  specialRequirements: '',
  companyName: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: []
})

// 文件处理函数
const handleExceed = () => {
  ElMessage.warning('最多只能上传5个文件')
}

const handleLogisticsFileChange = (file: any) => {
  if (!logisticsForm.attachments) {
    logisticsForm.attachments = []
  }
  logisticsForm.attachments.push(file.raw)
}

const removeLogisticsAttachment = (index: number) => {
  logisticsForm.attachments.splice(index, 1)
}

const handleStorageFileChange = (file: any) => {
  if (!storageForm.attachments) {
    storageForm.attachments = []
  }
  storageForm.attachments.push(file.raw)
}

const removeStorageAttachment = (index: number) => {
  storageForm.attachments.splice(index, 1)
}

const handleDemandFileChange = (file: any) => {
  if (!demandForm.attachments) {
    demandForm.attachments = []
  }
  demandForm.attachments.push(file.raw)
}

const removeDemandAttachment = (index: number) => {
  demandForm.attachments.splice(index, 1)
}

const submitLogistics = () => {
  const newLogistics = {
    id: Date.now(),
    ...logisticsForm,
    status: 'pending',
    createTime: new Date().toISOString()
  }
  
  // 保存到待审核列表
  const pendingLogistics = JSON.parse(localStorage.getItem('pendingLogistics') || '[]')
  pendingLogistics.push(newLogistics)
  localStorage.setItem('pendingLogistics', JSON.stringify(pendingLogistics))
  
  // 保存到我的提交
  const myLogistics = JSON.parse(localStorage.getItem('myLogisticsSubmissions') || '[]')
  myLogistics.push(newLogistics)
  localStorage.setItem('myLogisticsSubmissions', JSON.stringify(myLogistics))
  
  ElMessage.success('物流服务提交审核成功')
  showLogisticsDialog.value = false
  loadMySubmissions()
}

const submitStorage = () => {
  const newStorage = {
    id: Date.now(),
    ...storageForm,
    status: 'pending',
    createTime: new Date().toISOString()
  }
  
  // 保存到待审核列表
  const pendingWarehouse = JSON.parse(localStorage.getItem('pendingWarehouse') || '[]')
  pendingWarehouse.push(newStorage)
  localStorage.setItem('pendingWarehouse', JSON.stringify(pendingWarehouse))
  
  // 保存到我的提交
  const myStorage = JSON.parse(localStorage.getItem('myStorageSubmissions') || '[]')
  myStorage.push(newStorage)
  localStorage.setItem('myStorageSubmissions', JSON.stringify(myStorage))
  
  ElMessage.success('仓储服务提交审核成功')
  showStorageDialog.value = false
  loadMySubmissions()
}

const submitDemand = () => {
  const newDemand = {
    id: Date.now(),
    ...demandForm,
    status: 'pending',
    createTime: new Date().toISOString()
  }
  
  // 保存到待审核列表
  const pendingDemand = JSON.parse(localStorage.getItem('pendingDemand') || '[]')
  pendingDemand.push(newDemand)
  localStorage.setItem('pendingDemand', JSON.stringify(pendingDemand))
  
  // 保存到我的提交
  const myDemand = JSON.parse(localStorage.getItem('myDemandSubmissions') || '[]')
  myDemand.push(newDemand)
  localStorage.setItem('myDemandSubmissions', JSON.stringify(myDemand))
  
  ElMessage.success('物流需求提交审核成功')
  showDemandDialog.value = false
  loadMySubmissions()
}

const contactLogistics = (item: any) => {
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
    activityTitle: item.route,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'logistics'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交预约请求，我们将尽快与您联系')
}

const reserveStorage = (item: any) => {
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
    activityTitle: item.location,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'storage'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交预约请求，我们将尽快与您联系')
}

const contactDemander = (item: any) => {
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
    activityTitle: item.goodsType,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'demand'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交承接请求，我们将尽快与您联系')
}

const loadMySubmissions = () => {
  // 加载我的物流提交
  const myLogisticsData = localStorage.getItem('myLogisticsSubmissions')
  if (myLogisticsData) {
    const myLogistics = JSON.parse(myLogisticsData)
    
    // 检查每个提交的状态，更新为已发布或已拒绝
    const logisticsList = JSON.parse(localStorage.getItem('logisticsList') || '[]')
    const removedLogisticsList = JSON.parse(localStorage.getItem('removedLogisticsList') || '[]')
    
    myLogisticsSubmissions.value = myLogistics.map((item: any) => {
      if (logisticsList.some((logistics: any) => logistics.id === item.id)) {
        return { ...item, status: 'published' }
      } else if (removedLogisticsList.some((logistics: any) => logistics.id === item.id)) {
        return { ...item, status: 'removed' }
      } else if (item.status === 'pending') {
        // 检查是否被拒绝（不在待审核列表中）
        const pendingLogistics = JSON.parse(localStorage.getItem('pendingLogistics') || '[]')
        if (!pendingLogistics.some((pending: any) => pending.id === item.id)) {
          return { ...item, status: 'rejected' }
        }
      }
      return item
    })
  }
  
  // 加载我的仓储提交
  const myStorageData = localStorage.getItem('myStorageSubmissions')
  if (myStorageData) {
    const myStorage = JSON.parse(myStorageData)
    
    // 检查每个提交的状态，更新为已发布或已拒绝
    const warehouseList = JSON.parse(localStorage.getItem('warehouseList') || '[]')
    const removedWarehouseList = JSON.parse(localStorage.getItem('removedWarehouseList') || '[]')
    
    myStorageSubmissions.value = myStorage.map((item: any) => {
      if (warehouseList.some((warehouse: any) => warehouse.id === item.id)) {
        return { ...item, status: 'published' }
      } else if (removedWarehouseList.some((warehouse: any) => warehouse.id === item.id)) {
        return { ...item, status: 'removed' }
      } else if (item.status === 'pending') {
        // 检查是否被拒绝（不在待审核列表中）
        const pendingWarehouse = JSON.parse(localStorage.getItem('pendingWarehouse') || '[]')
        if (!pendingWarehouse.some((pending: any) => pending.id === item.id)) {
          return { ...item, status: 'rejected' }
        }
      }
      return item
    })
  }
  
  // 加载我的需求提交
  const myDemandData = localStorage.getItem('myDemandSubmissions')
  if (myDemandData) {
    const myDemand = JSON.parse(myDemandData)
    
    // 检查每个提交的状态，更新为已发布或已拒绝
    const demandList = JSON.parse(localStorage.getItem('demandList') || '[]')
    const removedDemandList = JSON.parse(localStorage.getItem('removedDemandList') || '[]')
    
    myDemandSubmissions.value = myDemand.map((item: any) => {
      if (demandList.some((demand: any) => demand.id === item.id)) {
        return { ...item, status: 'published' }
      } else if (removedDemandList.some((demand: any) => demand.id === item.id)) {
        return { ...item, status: 'removed' }
      } else if (item.status === 'pending') {
        // 检查是否被拒绝（不在待审核列表中）
        const pendingDemand = JSON.parse(localStorage.getItem('pendingDemand') || '[]')
        if (!pendingDemand.some((pending: any) => pending.id === item.id)) {
          return { ...item, status: 'rejected' }
        }
      }
      return item
    })
  }
}

const loadPublishedItems = () => {
  // 加载已发布的物流服务
  const logisticsData = localStorage.getItem('logisticsList')
  if (logisticsData) {
    const publishedLogistics = JSON.parse(logisticsData)
    // 将已发布的物流服务添加到列表中
    publishedLogistics.forEach((item: any) => {
      if (!logisticsList.value.some((logistics: any) => logistics.id === item.id)) {
        logisticsList.value.push({
          ...item,
          status: item.available || 'available'
        })
      }
    })
  }
  
  // 加载已发布的仓储服务
  const warehouseData = localStorage.getItem('warehouseList')
  if (warehouseData) {
    const publishedWarehouse = JSON.parse(warehouseData)
    // 将已发布的仓储服务添加到列表中
    publishedWarehouse.forEach((item: any) => {
      if (!storageList.value.some((storage: any) => storage.id === item.id)) {
        storageList.value.push({
          ...item,
          status: item.available || 'available'
        })
      }
    })
  }
  
  // 加载已发布的物流需求
  const demandData = localStorage.getItem('demandList')
  if (demandData) {
    const publishedDemand = JSON.parse(demandData)
    // 将已发布的物流需求添加到列表中
    publishedDemand.forEach((item: any) => {
      if (!demandList.value.some((demand: any) => demand.id === item.id)) {
        demandList.value.push(item)
      }
    })
  }
}

const removeMyLogistics = (id: number) => {
  try {
    // 从已发布列表中移除
    const logisticsData = localStorage.getItem('logisticsList')
    if (logisticsData) {
      const logisticsList = JSON.parse(logisticsData)
      const index = logisticsList.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        const removedLogistics = logisticsList[index]
        const updatedLogisticsList = logisticsList.filter((item: any) => item.id !== id)
        localStorage.setItem('logisticsList', JSON.stringify(updatedLogisticsList))
        
        // 添加到已下架列表
        const removedLogisticsData = localStorage.getItem('removedLogisticsList')
        const removedLogisticsList = removedLogisticsData ? JSON.parse(removedLogisticsData) : []
        removedLogisticsList.push(removedLogistics)
        localStorage.setItem('removedLogisticsList', JSON.stringify(removedLogisticsList))
        
        // 更新我的提交状态
        const myLogisticsData = localStorage.getItem('myLogisticsSubmissions')
        if (myLogisticsData) {
          const myLogisticsList = JSON.parse(myLogisticsData)
          const updatedMyLogisticsList = myLogisticsList.map((item: any) => {
            if (item.id === id) {
              return { ...item, status: 'removed' }
            }
            return item
          })
          localStorage.setItem('myLogisticsSubmissions', JSON.stringify(updatedMyLogisticsList))
        }
        
        ElMessage.success('物流服务已下架')
        loadMySubmissions()
        loadPublishedItems()
      }
    }
  } catch (error) {
    console.error('下架物流服务失败:', error)
    ElMessage.error('下架失败，请刷新页面重试')
  }
}

const removeMyStorage = (id: number) => {
  try {
    // 从已发布列表中移除
    const warehouseData = localStorage.getItem('warehouseList')
    if (warehouseData) {
      const warehouseList = JSON.parse(warehouseData)
      const index = warehouseList.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        const removedWarehouse = warehouseList[index]
        const updatedWarehouseList = warehouseList.filter((item: any) => item.id !== id)
        localStorage.setItem('warehouseList', JSON.stringify(updatedWarehouseList))
        
        // 添加到已下架列表
        const removedWarehouseData = localStorage.getItem('removedWarehouseList')
        const removedWarehouseList = removedWarehouseData ? JSON.parse(removedWarehouseData) : []
        removedWarehouseList.push(removedWarehouse)
        localStorage.setItem('removedWarehouseList', JSON.stringify(removedWarehouseList))
        
        // 更新我的提交状态
        const myStorageData = localStorage.getItem('myStorageSubmissions')
        if (myStorageData) {
          const myStorageList = JSON.parse(myStorageData)
          const updatedMyStorageList = myStorageList.map((item: any) => {
            if (item.id === id) {
              return { ...item, status: 'removed' }
            }
            return item
          })
          localStorage.setItem('myStorageSubmissions', JSON.stringify(updatedMyStorageList))
        }
        
        ElMessage.success('仓储服务已下架')
        loadMySubmissions()
        loadPublishedItems()
      }
    }
  } catch (error) {
    console.error('下架仓储服务失败:', error)
    ElMessage.error('下架失败，请刷新页面重试')
  }
}

const removeMyDemand = (id: number) => {
  try {
    // 从已发布列表中移除
    const demandData = localStorage.getItem('demandList')
    if (demandData) {
      const demandList = JSON.parse(demandData)
      const index = demandList.findIndex((item: any) => item.id === id)
      if (index !== -1) {
        const removedDemand = demandList[index]
        const updatedDemandList = demandList.filter((item: any) => item.id !== id)
        localStorage.setItem('demandList', JSON.stringify(updatedDemandList))
        
        // 添加到已下架列表
        const removedDemandData = localStorage.getItem('removedDemandList')
        const removedDemandList = removedDemandData ? JSON.parse(removedDemandData) : []
        removedDemandList.push(removedDemand)
        localStorage.setItem('removedDemandList', JSON.stringify(removedDemandList))
        
        // 更新我的提交状态
        const myDemandData = localStorage.getItem('myDemandSubmissions')
        if (myDemandData) {
          const myDemandList = JSON.parse(myDemandData)
          const updatedMyDemandList = myDemandList.map((item: any) => {
            if (item.id === id) {
              return { ...item, status: 'removed' }
            }
            return item
          })
          localStorage.setItem('myDemandSubmissions', JSON.stringify(updatedMyDemandList))
        }
        
        ElMessage.success('物流需求已下架')
        loadMySubmissions()
        loadPublishedItems()
      }
    }
  } catch (error) {
    console.error('下架物流需求失败:', error)
    ElMessage.error('下架失败，请刷新页面重试')
  }
}

const formatDate = (dateString: string) => {
  if (!dateString) return '暂无日期'
  const date = new Date(dateString)
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`
}

onMounted(() => {
  loadMySubmissions()
  loadPublishedItems()
  
  // 只在localStorage中没有数据时添加测试数据
  if (!localStorage.getItem('pendingLogistics') && !localStorage.getItem('pendingWarehouse') && !localStorage.getItem('pendingDemand')) {
    // 创建测试数据
    const testLogistics = {
      id: Date.now(),
      route: '测试路线',
      vehicleType: '测试车型',
      loadCapacity: '测试载重',
      dispatchTime: '2024-01-01',
      price: '测试报价',
      companyName: '测试公司',
      contactName: '测试联系人',
      contactPhone: '测试电话',
      description: '测试描述',
      status: 'pending',
      createTime: new Date().toISOString()
    }
    
    const testStorage = {
      id: Date.now() + 1,
      location: '测试位置',
      area: '测试面积',
      rent: '测试租金',
      facilities: '测试设施',
      companyName: '测试仓储公司',
      contactName: '测试联系人',
      contactPhone: '测试电话',
      description: '测试描述',
      status: 'pending',
      createTime: new Date().toISOString()
    }
    
    const testDemand = {
      id: Date.now() + 2,
      goodsType: '测试货物',
      weightVolume: '测试重量/体积',
      loadingPlace: '测试装货地',
      unloadingPlace: '测试卸货地',
      expectedFreight: '测试期望运费',
      urgent: false,
      specialRequirements: '测试特殊要求',
      companyName: '测试需求公司',
      contactName: '测试联系人',
      contactPhone: '测试电话',
      description: '测试描述',
      status: 'pending',
      createTime: new Date().toISOString()
    }
    
    // 保存到待审核列表
    const pendingLogistics = JSON.parse(localStorage.getItem('pendingLogistics') || '[]')
    pendingLogistics.push(testLogistics)
    localStorage.setItem('pendingLogistics', JSON.stringify(pendingLogistics))
    
    const pendingWarehouse = JSON.parse(localStorage.getItem('pendingWarehouse') || '[]')
    pendingWarehouse.push(testStorage)
    localStorage.setItem('pendingWarehouse', JSON.stringify(pendingWarehouse))
    
    const pendingDemand = JSON.parse(localStorage.getItem('pendingDemand') || '[]')
    pendingDemand.push(testDemand)
    localStorage.setItem('pendingDemand', JSON.stringify(pendingDemand))
    
    console.log('测试数据创建成功，包含companyName字段')
  }
})
</script>

<style scoped>
.logistics-page {
  padding: 20px;
}

.tab-actions {
  margin-bottom: 20px;
}

.logistics-list, .storage-list, .demand-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 20px;
}

.logistics-card, .storage-card, .demand-card {
  transition: transform 0.3s;
}

.logistics-card:hover, .storage-card:hover, .demand-card:hover {
  transform: translateY(-5px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.card-header h4 {
  font-size: 18px;
  color: #303133;
}

.logistics-info, .storage-info, .demand-info {
  margin: 15px 0;
}

.logistics-info p, .storage-info p, .demand-info p {
  margin-bottom: 8px;
  color: #606266;
}

.price {
  color: #f56c6c;
  font-weight: bold;
}

.card-footer {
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

.attachment-list {
  margin-top: 10px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
</style>
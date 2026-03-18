<template>
  <div class="manufacturing-page">
    <el-tabs v-model="activeTab" type="border-card">
      <!-- 设备共享 -->
      <el-tab-pane label="设备共享" name="equipment">
        <div class="tab-actions">
          <el-button type="primary" @click="showEquipmentDialog = true">
            <el-icon><Plus /></el-icon> 发布设备
          </el-button>
        </div>

        <div class="equipment-list">
          <el-card v-for="item in equipmentList" :key="item.id" class="equipment-card" @click="goToDetail('equipment', item.id)">
            <div class="card-header">
              <h4>{{ item.name }}</h4>
              <el-tag type="success" v-if="item.status === 'available'">可使用</el-tag>
              <el-tag type="info" v-else>已预订</el-tag>
            </div>
            
            <div class="equipment-info">
              <p><strong>型号:</strong> {{ item.model }}</p>
              <p><strong>规格:</strong> {{ item.specification }}</p>
              <p><strong>所在地:</strong> {{ item.location }}</p>
              <p><strong>租金:</strong> <span class="price">{{ item.rent }}</span></p>
              <p><strong>可使用时间:</strong> {{ item.availableTime }}</p>
              <p v-if="item.description" class="description"><strong>详情:</strong> {{ item.description }}</p>
            </div>

            <div class="attachments" v-if="item.attachments?.length">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="reserveEquipment(item)">
                预约使用
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 产能共享 -->
      <el-tab-pane label="产能共享" name="capacity">
        <div class="tab-actions">
          <el-button type="primary" @click="showCapacityDialog = true">
            <el-icon><Plus /></el-icon> 发布产能
          </el-button>
        </div>

        <div class="capacity-list">
          <el-card v-for="item in capacityList" :key="item.id" class="capacity-card" @click="goToDetail('capacity', item.id)">
            <div class="card-header">
              <h4>{{ item.process }}</h4>
              <el-tag type="success" v-if="item.status === 'available'">可接单</el-tag>
              <el-tag type="info" v-else>已接满</el-tag>
            </div>
            
            <div class="capacity-info">
              <p><strong>工艺类型:</strong> {{ item.processType }}</p>
              <p><strong>产能:</strong> {{ item.capacity }}</p>
              <p><strong>交期:</strong> {{ item.deliveryTime }}</p>
              <p><strong>报价:</strong> <span class="price">{{ item.price }}</span></p>
              <p><strong>质量标准:</strong> {{ item.qualityStandard }}</p>
              <p v-if="item.description" class="description"><strong>详情:</strong> {{ item.description }}</p>
            </div>

            <div class="attachments" v-if="item.attachments?.length">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="orderCapacity(item)">
                下单生产
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 技术共享 -->
      <el-tab-pane label="技术共享" name="technology">
        <div class="tab-actions">
          <el-button type="primary" @click="showTechnologyDialog = true">
            <el-icon><Plus /></el-icon> 发布技术
          </el-button>
        </div>

        <div class="technology-list">
          <el-card v-for="item in technologyList" :key="item.id" class="technology-card" @click="goToDetail('technology', item.id)">
            <div class="card-header">
              <h4>{{ item.title }}</h4>
              <el-tag type="success" v-if="item.status === 'available'">可咨询</el-tag>
              <el-tag type="info" v-else>已合作</el-tag>
            </div>
            
            <div class="technology-info">
              <p><strong>技术领域:</strong> {{ item.field }}</p>
              <p><strong>技术成熟度:</strong> {{ item.maturity }}</p>
              <p><strong>应用场景:</strong> {{ item.application }}</p>
              <p><strong>咨询费用:</strong> <span class="price">{{ item.consultationFee }}</span></p>
              <p><strong>技术简介:</strong> {{ item.description }}</p>
            </div>

            <div class="attachments" v-if="item.attachments?.length">
              <el-link type="primary" v-for="file in item.attachments" :key="file.name" :href="file.url">
                <el-icon><Document /></el-icon> {{ file.name }}
              </el-link>
            </div>

            <div class="card-footer">
              <span class="company">{{ item.companyName }}</span>
              <el-button type="primary" size="small" @click.stop="consultTechnology(item)">
                咨询合作
              </el-button>
            </div>
          </el-card>
        </div>
      </el-tab-pane>

      <!-- 我的提交 -->
      <el-tab-pane label="我的提交" name="my-submissions">
        <div class="submission-tabs">
          <el-tabs v-model="submissionTab" type="border-card">
            <!-- 设备共享提交记录 -->
            <el-tab-pane label="设备共享" name="my-equipment">
              <el-table :data="myEquipmentSubmissions" style="width: 100%">
                <el-table-column prop="name" label="设备名称" />
                <el-table-column prop="model" label="设备型号" width="120" />
                <el-table-column prop="rent" label="租金" width="100" />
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
                    <el-button type="danger" size="small" @click="removeMyEquipment(scope.row.id)" v-if="scope.row.status === '已发布'">
                      下架
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreMyEquipment(scope.row.id)" v-else-if="scope.row.status === '已下架'">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 产能共享提交记录 -->
            <el-tab-pane label="产能共享" name="my-capacity">
              <el-table :data="myCapacitySubmissions" style="width: 100%">
                <el-table-column prop="process" label="工艺名称" />
                <el-table-column prop="processType" label="工艺类型" width="120" />
                <el-table-column prop="price" label="报价" width="100" />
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
                    <el-button type="danger" size="small" @click="removeMyCapacity(scope.row.id)" v-if="scope.row.status === '已发布'">
                      下架
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreMyCapacity(scope.row.id)" v-else-if="scope.row.status === '已下架'">
                      上架
                    </el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>

            <!-- 技术共享提交记录 -->
            <el-tab-pane label="技术共享" name="my-technology">
              <el-table :data="myTechnologySubmissions" style="width: 100%">
                <el-table-column prop="title" label="技术标题" />
                <el-table-column prop="field" label="技术领域" width="120" />
                <el-table-column prop="consultationFee" label="咨询费用" width="120" />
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
                    <el-button type="danger" size="small" @click="removeMyTechnology(scope.row.id)" v-if="scope.row.status === '已发布'">
                      下架
                    </el-button>
                    <el-button type="primary" size="small" @click="restoreMyTechnology(scope.row.id)" v-else-if="scope.row.status === '已下架'">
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

    <!-- 发布设备对话框 -->
    <el-dialog v-model="showEquipmentDialog" title="发布设备共享" width="600px">
      <el-form :model="equipmentForm" label-width="100px">
        <el-form-item label="设备名称" required>
          <el-input v-model="equipmentForm.name" placeholder="请输入设备名称" />
        </el-form-item>
        <el-form-item label="设备型号" required>
          <el-input v-model="equipmentForm.model" placeholder="请输入设备型号" />
        </el-form-item>
        <el-form-item label="设备规格" required>
          <el-input v-model="equipmentForm.specification" placeholder="请输入设备规格" />
        </el-form-item>
        <el-form-item label="所在地" required>
          <el-input v-model="equipmentForm.location" placeholder="请输入所在地" />
        </el-form-item>
        <el-form-item label="租金" required>
          <el-input v-model="equipmentForm.rent" placeholder="请输入租金" />
        </el-form-item>
        <el-form-item label="可使用时间" required>
          <el-date-picker v-model="equipmentForm.availableTime" type="date" placeholder="选择时间" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="equipmentForm.contactName" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="equipmentForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情公告">
          <el-input v-model="equipmentForm.description" type="textarea" rows="4" placeholder="请输入设备详情" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleEquipmentFileChange"
            :show-file-list="false"
          >
            <el-button type="primary">点击上传</el-button>
          </el-upload>
          <div class="file-list" v-if="equipmentForm.attachments.length">
            <el-tag v-for="(file, index) in equipmentForm.attachments" :key="index" closable @close="removeEquipmentFile(index)" class="file-tag">
              <el-icon><Document /></el-icon>
              <span>{{ file.name }}</span>
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showEquipmentDialog = false">取消</el-button>
        <el-button type="primary" @click="submitEquipment">提交审核</el-button>
      </template>
    </el-dialog>

    <!-- 发布产能对话框 -->
    <el-dialog v-model="showCapacityDialog" title="发布产能共享" width="600px">
      <el-form :model="capacityForm" label-width="100px">
        <el-form-item label="工艺名称" required>
          <el-input v-model="capacityForm.process" placeholder="请输入工艺名称" />
        </el-form-item>
        <el-form-item label="工艺类型" required>
          <el-input v-model="capacityForm.processType" placeholder="请输入工艺类型" />
        </el-form-item>
        <el-form-item label="产能" required>
          <el-input v-model="capacityForm.capacity" placeholder="请输入产能" />
        </el-form-item>
        <el-form-item label="交期" required>
          <el-input v-model="capacityForm.deliveryTime" placeholder="请输入交期" />
        </el-form-item>
        <el-form-item label="报价" required>
          <el-input v-model="capacityForm.price" placeholder="请输入报价" />
        </el-form-item>
        <el-form-item label="质量标准" required>
          <el-input v-model="capacityForm.qualityStandard" placeholder="请输入质量标准" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="capacityForm.contactName" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="capacityForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="详情公告">
          <el-input v-model="capacityForm.description" type="textarea" rows="4" placeholder="请输入产能详情" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleCapacityFileChange"
            :show-file-list="false"
          >
            <el-button type="primary">点击上传</el-button>
          </el-upload>
          <div class="file-list" v-if="capacityForm.attachments.length">
            <el-tag v-for="(file, index) in capacityForm.attachments" :key="index" closable @close="removeCapacityFile(index)" class="file-tag">
              <el-icon><Document /></el-icon>
              <span>{{ file.name }}</span>
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showCapacityDialog = false">取消</el-button>
        <el-button type="primary" @click="submitCapacity">提交审核</el-button>
      </template>
    </el-dialog>

    <!-- 发布技术对话框 -->
    <el-dialog v-model="showTechnologyDialog" title="发布技术共享" width="600px">
      <el-form :model="technologyForm" label-width="100px">
        <el-form-item label="技术标题" required>
          <el-input v-model="technologyForm.title" placeholder="请输入技术标题" />
        </el-form-item>
        <el-form-item label="技术领域" required>
          <el-input v-model="technologyForm.field" placeholder="请输入技术领域" />
        </el-form-item>
        <el-form-item label="技术成熟度" required>
          <el-input v-model="technologyForm.maturity" placeholder="请输入技术成熟度" />
        </el-form-item>
        <el-form-item label="应用场景" required>
          <el-input v-model="technologyForm.application" placeholder="请输入应用场景" />
        </el-form-item>
        <el-form-item label="咨询费用" required>
          <el-input v-model="technologyForm.consultationFee" placeholder="请输入咨询费用" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="technologyForm.contactName" placeholder="请输入联系人姓名" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="technologyForm.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="技术简介">
          <el-input v-model="technologyForm.description" type="textarea" rows="4" placeholder="请输入技术简介" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleTechnologyFileChange"
            :show-file-list="false"
          >
            <el-button type="primary">点击上传</el-button>
          </el-upload>
          <div class="file-list" v-if="technologyForm.attachments.length">
            <el-tag v-for="(file, index) in technologyForm.attachments" :key="index" closable @close="removeTechnologyFile(index)" class="file-tag">
              <el-icon><Document /></el-icon>
              <span>{{ file.name }}</span>
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showTechnologyDialog = false">取消</el-button>
        <el-button type="primary" @click="submitTechnology">提交审核</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()

// 跳转到详情页面
const goToDetail = (type: string, id: number) => {
  router.push(`/platform/manufacturing/${type}/${id}`)
}

// 类型定义
interface Attachment {
  name: string
  url: string
}

interface EquipmentItem {
  id: number
  name: string
  model: string
  specification: string
  location: string
  rent: string
  availableTime: string
  status: string
  companyName: string
  contactName?: string
  contactPhone?: string
  description?: string
  attachments: Attachment[]
  createTime?: string
}

interface CapacityItem {
  id: number
  process: string
  processType: string
  capacity: string
  deliveryTime: string
  price: string
  qualityStandard: string
  status: string
  companyName: string
  contactName?: string
  contactPhone?: string
  description?: string
  attachments: Attachment[]
  createTime?: string
}

interface TechnologyItem {
  id: number
  title: string
  field: string
  maturity: string
  application: string
  consultationFee: string
  description: string
  status: string
  companyName: string
  contactName?: string
  contactPhone?: string
  attachments: Attachment[]
  createTime?: string
}

const activeTab = ref('equipment')
const showEquipmentDialog = ref(false)
const showCapacityDialog = ref(false)
const showTechnologyDialog = ref(false)
const submissionTab = ref('my-equipment')
const myEquipmentSubmissions = ref<any[]>([])
const myCapacitySubmissions = ref<any[]>([])
const myTechnologySubmissions = ref<any[]>([])

// 模拟设备数据
const equipmentList = ref<EquipmentItem[]>([
  {
    id: 1,
    name: 'CNC加工中心',
    model: 'DMG MORI DMU 50',
    specification: '5轴联动',
    location: '上海市浦东新区',
    rent: '200元/小时',
    availableTime: '2024-02-10',
    status: 'available',
    companyName: '某某制造有限公司',
    attachments: []
  },
  {
    id: 2,
    name: '注塑机',
    model: '海天 HTF120X',
    specification: '120吨',
    location: '江苏省苏州市',
    rent: '150元/小时',
    availableTime: '2024-02-15',
    status: 'available',
    companyName: '某某塑料科技有限公司',
    attachments: []
  }
])

// 模拟产能数据
const capacityList = ref<CapacityItem[]>([
  {
    id: 1,
    process: '精密加工',
    processType: '数控加工',
    capacity: '1000件/月',
    deliveryTime: '7天',
    price: '50元/件',
    qualityStandard: 'ISO9001',
    status: 'available',
    companyName: '某某精密制造有限公司',
    attachments: []
  },
  {
    id: 2,
    process: '表面处理',
    processType: '阳极氧化',
    capacity: '5000件/月',
    deliveryTime: '3天',
    price: '10元/件',
    qualityStandard: 'GB/T 5237',
    status: 'available',
    companyName: '某某表面处理有限公司',
    attachments: []
  }
])

// 模拟技术数据
const technologyList = ref<TechnologyItem[]>([
  {
    id: 1,
    title: '高效节能电机技术',
    field: '电机制造',
    maturity: '成熟',
    application: '工业设备',
    consultationFee: '5000元/次',
    description: '该技术可提高电机效率15%以上，降低能耗，适用于各种工业设备。',
    status: 'available',
    companyName: '某某电机技术有限公司',
    attachments: []
  }
])

const equipmentForm = reactive({
  name: '',
  model: '',
  specification: '',
  location: '',
  rent: '',
  availableTime: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: [] as Attachment[]
})

const capacityForm = reactive({
  process: '',
  processType: '',
  capacity: '',
  deliveryTime: '',
  price: '',
  qualityStandard: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: [] as Attachment[]
})

const technologyForm = reactive({
  title: '',
  field: '',
  maturity: '',
  application: '',
  consultationFee: '',
  contactName: '',
  contactPhone: '',
  description: '',
  attachments: [] as Attachment[]
})

// 处理设备文件上传
const handleEquipmentFileChange = (file: any, fileList: any) => {
  // 只保留最新选择的文件，避免重复
  equipmentForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    equipmentForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 处理产能文件上传
const handleCapacityFileChange = (file: any, fileList: any) => {
  // 只保留最新选择的文件，避免重复
  capacityForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    capacityForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 处理技术文件上传
const handleTechnologyFileChange = (file: any, fileList: any) => {
  // 只保留最新选择的文件，避免重复
  technologyForm.attachments = []
  // 添加新文件
  fileList.forEach((f: any) => {
    technologyForm.attachments.push({ name: f.name, url: '#' })
  })
}

// 删除设备文件
const removeEquipmentFile = (index: number) => {
  equipmentForm.attachments.splice(index, 1)
}

// 删除产能文件
const removeCapacityFile = (index: number) => {
  capacityForm.attachments.splice(index, 1)
}

// 删除技术文件
const removeTechnologyFile = (index: number) => {
  technologyForm.attachments.splice(index, 1)
}

// 提交设备审核
const submitEquipment = () => {
  ElMessage.success('设备共享已提交审核，等待管理员审核通过后发布')
  showEquipmentDialog.value = false
  // 保存到localStorage
  const pendingEquipment = JSON.parse(localStorage.getItem('pendingEquipment') || '[]')
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  pendingEquipment.push({
    ...equipmentForm,
    id: Date.now(),
    companyName: companyName,
    status: '待审核',
    createTime: new Date().toISOString()
  })
  localStorage.setItem('pendingEquipment', JSON.stringify(pendingEquipment))
  // 重置表单
  Object.assign(equipmentForm, {
    name: '',
    model: '',
    specification: '',
    location: '',
    rent: '',
    availableTime: '',
    contactName: '',
    contactPhone: '',
    description: '',
    attachments: []
  })
}

// 提交产能审核
const submitCapacity = () => {
  ElMessage.success('产能共享已提交审核，等待管理员审核通过后发布')
  showCapacityDialog.value = false
  // 保存到localStorage
  const pendingCapacity = JSON.parse(localStorage.getItem('pendingCapacity') || '[]')
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  pendingCapacity.push({
    ...capacityForm,
    id: Date.now(),
    companyName: companyName,
    status: '待审核',
    createTime: new Date().toISOString()
  })
  localStorage.setItem('pendingCapacity', JSON.stringify(pendingCapacity))
  // 重置表单
  Object.assign(capacityForm, {
    process: '',
    processType: '',
    capacity: '',
    deliveryTime: '',
    price: '',
    qualityStandard: '',
    contactName: '',
    contactPhone: '',
    description: '',
    attachments: []
  })
}

// 提交技术审核
const submitTechnology = () => {
  ElMessage.success('技术共享已提交审核，等待管理员审核通过后发布')
  showTechnologyDialog.value = false
  // 保存到localStorage
  const pendingTechnology = JSON.parse(localStorage.getItem('pendingTechnology') || '[]')
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  pendingTechnology.push({
    ...technologyForm,
    id: Date.now(),
    companyName: companyName,
    status: '待审核',
    createTime: new Date().toISOString()
  })
  localStorage.setItem('pendingTechnology', JSON.stringify(pendingTechnology))
  // 重置表单
  Object.assign(technologyForm, {
    title: '',
    field: '',
    maturity: '',
    application: '',
    consultationFee: '',
    contactName: '',
    contactPhone: '',
    description: '',
    attachments: []
  })
}

const reserveEquipment = (item: any) => {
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
    type: 'equipment'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交预约请求，我们将尽快与您联系')
}

const orderCapacity = (item: any) => {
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
    activityTitle: item.process,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'capacity'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交下单请求，我们将尽快与您联系')
}

const consultTechnology = (item: any) => {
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
    activityTitle: item.title,
    contactDate: new Date().toISOString(),
    userId: companyName,
    contactName: contactName,
    contactPhone: contactPhone,
    type: 'technology'
  })
  
  localStorage.setItem('contactInfo', JSON.stringify(contacts))
  ElMessage.success('已提交咨询请求，我们将尽快与您联系')
}

// 下架我的设备共享
const removeMyEquipment = (id: number) => {
  // 从设备列表中移除
  const equipmentData = localStorage.getItem('equipmentList')
  if (equipmentData) {
    const equipmentList = JSON.parse(equipmentData)
    const index = equipmentList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要下架的设备
      const removedEquipment = equipmentList[index]
      // 从已发布列表中移除
      const updatedEquipmentList = equipmentList.filter((item: any) => item.id !== id)
      localStorage.setItem('equipmentList', JSON.stringify(updatedEquipmentList))
      // 添加到已下架列表
      const removedEquipmentData = localStorage.getItem('removedEquipmentList')
      const removedEquipmentList = removedEquipmentData ? JSON.parse(removedEquipmentData) : []
      removedEquipmentList.push(removedEquipment)
      localStorage.setItem('removedEquipmentList', JSON.stringify(removedEquipmentList))
      ElMessage.success('设备共享已下架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 下架我的产能共享
const removeMyCapacity = (id: number) => {
  // 从产能列表中移除
  const capacityData = localStorage.getItem('capacityList')
  if (capacityData) {
    const capacityList = JSON.parse(capacityData)
    const index = capacityList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要下架的产能
      const removedCapacity = capacityList[index]
      // 从已发布列表中移除
      const updatedCapacityList = capacityList.filter((item: any) => item.id !== id)
      localStorage.setItem('capacityList', JSON.stringify(updatedCapacityList))
      // 添加到已下架列表
      const removedCapacityData = localStorage.getItem('removedCapacityList')
      const removedCapacityList = removedCapacityData ? JSON.parse(removedCapacityData) : []
      removedCapacityList.push(removedCapacity)
      localStorage.setItem('removedCapacityList', JSON.stringify(removedCapacityList))
      ElMessage.success('产能共享已下架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 下架我的技术共享
const removeMyTechnology = (id: number) => {
  // 从技术列表中移除
  const technologyData = localStorage.getItem('technologyList')
  if (technologyData) {
    const technologyList = JSON.parse(technologyData)
    const index = technologyList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要下架的技术
      const removedTechnology = technologyList[index]
      // 从已发布列表中移除
      const updatedTechnologyList = technologyList.filter((item: any) => item.id !== id)
      localStorage.setItem('technologyList', JSON.stringify(updatedTechnologyList))
      // 添加到已下架列表
      const removedTechnologyData = localStorage.getItem('removedTechnologyList')
      const removedTechnologyList = removedTechnologyData ? JSON.parse(removedTechnologyData) : []
      removedTechnologyList.push(removedTechnology)
      localStorage.setItem('removedTechnologyList', JSON.stringify(removedTechnologyList))
      ElMessage.success('技术共享已下架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 上架我的设备共享
const restoreMyEquipment = (id: number) => {
  // 从已下架列表中移除
  const removedEquipmentData = localStorage.getItem('removedEquipmentList')
  if (removedEquipmentData) {
    const removedEquipmentList = JSON.parse(removedEquipmentData)
    const index = removedEquipmentList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要上架的设备
      const restoredEquipment = removedEquipmentList[index]
      // 从已下架列表中移除
      const updatedRemovedEquipmentList = removedEquipmentList.filter((item: any) => item.id !== id)
      localStorage.setItem('removedEquipmentList', JSON.stringify(updatedRemovedEquipmentList))
      // 添加到已发布列表
      const equipmentData = localStorage.getItem('equipmentList')
      const equipmentList = equipmentData ? JSON.parse(equipmentData) : []
      equipmentList.push(restoredEquipment)
      localStorage.setItem('equipmentList', JSON.stringify(equipmentList))
      ElMessage.success('设备共享已上架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 上架我的产能共享
const restoreMyCapacity = (id: number) => {
  // 从已下架列表中移除
  const removedCapacityData = localStorage.getItem('removedCapacityList')
  if (removedCapacityData) {
    const removedCapacityList = JSON.parse(removedCapacityData)
    const index = removedCapacityList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要上架的产能
      const restoredCapacity = removedCapacityList[index]
      // 从已下架列表中移除
      const updatedRemovedCapacityList = removedCapacityList.filter((item: any) => item.id !== id)
      localStorage.setItem('removedCapacityList', JSON.stringify(updatedRemovedCapacityList))
      // 添加到已发布列表
      const capacityData = localStorage.getItem('capacityList')
      const capacityList = capacityData ? JSON.parse(capacityData) : []
      capacityList.push(restoredCapacity)
      localStorage.setItem('capacityList', JSON.stringify(capacityList))
      ElMessage.success('产能共享已上架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 上架我的技术共享
const restoreMyTechnology = (id: number) => {
  // 从已下架列表中移除
  const removedTechnologyData = localStorage.getItem('removedTechnologyList')
  if (removedTechnologyData) {
    const removedTechnologyList = JSON.parse(removedTechnologyData)
    const index = removedTechnologyList.findIndex((item: any) => item.id === id)
    if (index !== -1) {
      // 获取要上架的技术
      const restoredTechnology = removedTechnologyList[index]
      // 从已下架列表中移除
      const updatedRemovedTechnologyList = removedTechnologyList.filter((item: any) => item.id !== id)
      localStorage.setItem('removedTechnologyList', JSON.stringify(updatedRemovedTechnologyList))
      // 添加到已发布列表
      const technologyData = localStorage.getItem('technologyList')
      const technologyList = technologyData ? JSON.parse(technologyData) : []
      technologyList.push(restoredTechnology)
      localStorage.setItem('technologyList', JSON.stringify(technologyList))
      ElMessage.success('技术共享已上架')
      // 重新加载提交记录
      loadMySubmissions()
    }
  }
}

// 加载数据
const loadData = () => {
  // 加载设备共享
  const equipmentData = localStorage.getItem('equipmentList')
  if (equipmentData) {
    equipmentList.value = JSON.parse(equipmentData)
  }
  
  // 加载产能共享
  const capacityData = localStorage.getItem('capacityList')
  if (capacityData) {
    capacityList.value = JSON.parse(capacityData)
  }
  
  // 加载技术共享
  const technologyData = localStorage.getItem('technologyList')
  if (technologyData) {
    technologyList.value = JSON.parse(technologyData)
  }
}

// 加载我的提交记录
const loadMySubmissions = () => {
  // 获取用户信息中的公司名称
  const userInfo = localStorage.getItem('user')
  const companyName = userInfo ? JSON.parse(userInfo).company_name || '您的公司' : '您的公司'
  
  // 加载待审核的设备共享
  const pendingEquipmentData = localStorage.getItem('pendingEquipment')
  if (pendingEquipmentData) {
    const pendingEquipment = JSON.parse(pendingEquipmentData)
    myEquipmentSubmissions.value = pendingEquipment.filter((item: any) => item.companyName === companyName)
  }
  
  // 加载已发布的设备共享
  const equipmentData = localStorage.getItem('equipmentList')
  if (equipmentData) {
    const equipmentList = JSON.parse(equipmentData)
    const publishedEquipment = equipmentList.filter((item: any) => item.companyName === companyName)
    myEquipmentSubmissions.value = [...myEquipmentSubmissions.value, ...publishedEquipment]
  }
  
  // 加载已下架的设备共享
  const removedEquipmentData = localStorage.getItem('removedEquipmentList')
  if (removedEquipmentData) {
    const removedEquipmentList = JSON.parse(removedEquipmentData)
    const userRemovedEquipment = removedEquipmentList.filter((item: any) => item.companyName === companyName)
    // 标记为已下架状态
    userRemovedEquipment.forEach((item: any) => {
      item.status = '已下架'
    })
    myEquipmentSubmissions.value = [...myEquipmentSubmissions.value, ...userRemovedEquipment]
  }
  
  // 加载待审核的产能共享
  const pendingCapacityData = localStorage.getItem('pendingCapacity')
  if (pendingCapacityData) {
    const pendingCapacity = JSON.parse(pendingCapacityData)
    myCapacitySubmissions.value = pendingCapacity.filter((item: any) => item.companyName === companyName)
  }
  
  // 加载已发布的产能共享
  const capacityData = localStorage.getItem('capacityList')
  if (capacityData) {
    const capacityList = JSON.parse(capacityData)
    const publishedCapacity = capacityList.filter((item: any) => item.companyName === companyName)
    myCapacitySubmissions.value = [...myCapacitySubmissions.value, ...publishedCapacity]
  }
  
  // 加载已下架的产能共享
  const removedCapacityData = localStorage.getItem('removedCapacityList')
  if (removedCapacityData) {
    const removedCapacityList = JSON.parse(removedCapacityData)
    const userRemovedCapacity = removedCapacityList.filter((item: any) => item.companyName === companyName)
    // 标记为已下架状态
    userRemovedCapacity.forEach((item: any) => {
      item.status = '已下架'
    })
    myCapacitySubmissions.value = [...myCapacitySubmissions.value, ...userRemovedCapacity]
  }
  
  // 加载待审核的技术共享
  const pendingTechnologyData = localStorage.getItem('pendingTechnology')
  if (pendingTechnologyData) {
    const pendingTechnology = JSON.parse(pendingTechnologyData)
    myTechnologySubmissions.value = pendingTechnology.filter((item: any) => item.companyName === companyName)
  }
  
  // 加载已发布的技术共享
  const technologyData = localStorage.getItem('technologyList')
  if (technologyData) {
    const technologyList = JSON.parse(technologyData)
    const publishedTechnology = technologyList.filter((item: any) => item.companyName === companyName)
    myTechnologySubmissions.value = [...myTechnologySubmissions.value, ...publishedTechnology]
  }
  
  // 加载已下架的技术共享
  const removedTechnologyData = localStorage.getItem('removedTechnologyList')
  if (removedTechnologyData) {
    const removedTechnologyList = JSON.parse(removedTechnologyData)
    const userRemovedTechnology = removedTechnologyList.filter((item: any) => item.companyName === companyName)
    // 标记为已下架状态
    userRemovedTechnology.forEach((item: any) => {
      item.status = '已下架'
    })
    myTechnologySubmissions.value = [...myTechnologySubmissions.value, ...userRemovedTechnology]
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
  if (status === '已发布') return 'success'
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
.manufacturing-page {
  padding: 20px;
}

.tab-actions {
  margin-bottom: 20px;
}

.equipment-list, .capacity-list, .technology-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 20px;
}

.equipment-card, .capacity-card, .technology-card {
  transition: transform 0.3s;
  display: flex;
  flex-direction: column;
  height: 100%;
}

.equipment-card .el-card__body,
.capacity-card .el-card__body,
.technology-card .el-card__body {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.equipment-card:hover, .capacity-card:hover, .technology-card:hover {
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

.equipment-info, .capacity-info, .technology-info {
  margin: 15px 0;
  flex: 1;
}

.equipment-info p, .capacity-info p, .technology-info p {
  margin-bottom: 8px;
  color: #606266;
}

.description {
  margin-top: 10px;
  line-height: 1.5;
}

.price {
  color: #f56c6c;
  font-weight: bold;
}

.attachments {
  margin: 15px 0;
}

.attachments .el-link {
  margin-right: 15px;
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

.submission-tabs {
  margin-top: 20px;
}

.submission-tabs .el-tabs__content {
  padding-top: 20px;
}
</style>
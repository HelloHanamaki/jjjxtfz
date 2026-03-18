<!-- D:\biancheng\industry-platform\frontend\src\views\finance\FinanceView.vue -->
<template>
  <div class="finance-page">
    <div class="page-header">
      <h3>金融服务</h3>
      <p class="desc">为企业提供专业的金融解决方案，助力企业发展</p>
    </div>

    <!-- 贷款产品展示 -->
    <div class="loan-products">
      <h4 class="section-title">贷款产品</h4>
      <div class="product-grid">
        <el-card v-for="product in loanProducts" :key="product.id" class="product-card">
          <div class="product-header">
            <h5>{{ product.name }}</h5>
            <el-tag :type="product.type === 'bank' ? 'primary' : 'success'">
              {{ product.type === 'bank' ? '银行产品' : '金融机构' }}
            </el-tag>
          </div>
          
          <div class="product-info">
            <p><strong>额度:</strong> {{ product.amount }}</p>
            <p><strong>利率:</strong> <span class="rate">{{ product.rate }}</span></p>
            <p><strong>期限:</strong> {{ product.term }}</p>
            <p><strong>申请条件:</strong> {{ product.conditions }}</p>
            <p><strong>所需材料:</strong> {{ product.requiredMaterials }}</p>
          </div>

          <div class="product-footer">
            <span class="provider">{{ product.provider }}</span>
            <el-button type="primary" size="small" @click="applyLoan(product)">
              立即申请
            </el-button>
          </div>
        </el-card>
      </div>
    </div>

    <!-- 金融咨询 -->
    <div class="finance-consultation">
      <h4 class="section-title">金融咨询</h4>
      <el-card class="consultation-card">
        <div class="consultation-content">
          <div class="consultation-info">
            <h5>专业金融顾问</h5>
            <p>我们的金融顾问团队将为您提供一对一的专业咨询服务，帮助您选择最适合的金融产品。</p>
            <div class="contact-info">
              <p><el-icon><Phone /></el-icon> 咨询热线: 400-888-8888</p>
              <p><el-icon><ChatDotRound /></el-icon> 在线咨询: 工作日 9:00-18:00</p>
            </div>
          </div>
          <div class="consultation-form">
            <el-button type="primary" size="large" @click="showConsultDialog = true">
              预约咨询
            </el-button>
          </div>
        </div>
      </el-card>
    </div>

    <!-- 预约咨询对话框 -->
    <el-dialog v-model="showConsultDialog" title="预约金融咨询" width="500px">
      <el-form :model="consultForm" label-width="100px">
        <el-form-item label="企业名称" required>
          <el-input v-model="consultForm.companyName" placeholder="请输入企业名称" />
        </el-form-item>
        <el-form-item label="联系人" required>
          <el-input v-model="consultForm.contactName" placeholder="请输入联系人" />
        </el-form-item>
        <el-form-item label="联系电话" required>
          <el-input v-model="consultForm.phone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="咨询内容" required>
          <el-input v-model="consultForm.content" type="textarea" rows="3" placeholder="请简要描述您的咨询需求" />
        </el-form-item>
        <el-form-item label="预约时间">
          <el-date-picker v-model="consultForm.appointmentTime" type="datetime" placeholder="选择预约时间" />
        </el-form-item>
        <el-form-item label="附件">
          <el-upload
            class="upload-demo"
            action="#"
            :on-change="handleFileChange"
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
          <div v-if="consultForm.attachments && consultForm.attachments.length > 0" class="attachment-list">
            <el-tag
              v-for="(file, index) in consultForm.attachments"
              :key="index"
              closable
              @close="removeAttachment(index)"
            >
              {{ file.name }}
            </el-tag>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showConsultDialog = false">取消</el-button>
        <el-button type="primary" @click="submitConsult">提交预约</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage, ElIcon } from 'element-plus'
import { Upload, Phone, ChatDotRound } from '@element-plus/icons-vue'

const showConsultDialog = ref(false)

// 模拟贷款产品数据
const loanProducts = ref([
  {
    id: 1,
    name: '企业经营贷',
    type: 'bank',
    amount: '最高1000万',
    rate: '3.85%起',
    term: '1-5年',
    conditions: '企业成立满2年，有稳定经营流水',
    requiredMaterials: '营业执照、财务报表、经营流水',
    provider: '中国工商银行'
  },
  {
    id: 2,
    name: '供应链金融',
    type: 'bank',
    amount: '最高500万',
    rate: '4.2%起',
    term: '6个月-3年',
    conditions: '核心企业上下游供应商',
    requiredMaterials: '贸易合同、发票、应收账款证明',
    provider: '中国建设银行'
  },
  {
    id: 3,
    name: '设备融资租赁',
    type: 'finance',
    amount: '最高800万',
    rate: '4.5%起',
    term: '1-5年',
    conditions: '购买生产设备',
    requiredMaterials: '设备购买合同、企业资质',
    provider: '某某金融租赁公司'
  },
  {
    id: 4,
    name: '小额周转贷',
    type: 'finance',
    amount: '最高50万',
    rate: '5.0%起',
    term: '1-12个月',
    conditions: '企业成立满1年',
    requiredMaterials: '营业执照、近6个月流水',
    provider: '某某小额贷款公司'
  }
])

const consultForm = reactive({
  companyName: '',
  contactName: '',
  phone: '',
  content: '',
  appointmentTime: '',
  attachments: []
})

const applyLoan = (product: any) => {
  ElMessage.success(`正在申请 ${product.name}`)
}

// 文件处理函数
const handleExceed = () => {
  ElMessage.warning('最多只能上传5个文件')
}

const handleFileChange = (file: any) => {
  if (!consultForm.attachments) {
    consultForm.attachments = []
  }
  consultForm.attachments.push(file.raw)
}

const removeAttachment = (index: number) => {
  consultForm.attachments.splice(index, 1)
}

const submitConsult = () => {
  ElMessage.success('预约咨询提交成功，我们会尽快联系您')
  showConsultDialog.value = false
}
</script>

<style scoped>
.finance-page {
  padding: 20px;
}

.page-header {
  margin-bottom: 30px;
}

.page-header h3 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 10px;
}

.page-header .desc {
  color: #909399;
  font-size: 14px;
}

.section-title {
  font-size: 18px;
  color: #303133;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #ebeef5;
}

.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}

.product-card {
  transition: transform 0.3s;
}

.product-card:hover {
  transform: translateY(-5px);
}

.product-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.product-header h5 {
  font-size: 16px;
  color: #303133;
}

.product-info {
  margin: 15px 0;
}

.product-info p {
  margin-bottom: 8px;
  color: #606266;
  font-size: 14px;
}

.rate {
  color: #f56c6c;
  font-weight: bold;
}

.product-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 20px;
  padding-top: 15px;
  border-top: 1px solid #ebeef5;
}

.provider {
  color: #409EFF;
  font-size: 14px;
}

.consultation-card {
  margin-top: 20px;
}

.consultation-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 40px;
}

.consultation-info {
  flex: 1;
}

.consultation-info h5 {
  font-size: 18px;
  color: #303133;
  margin-bottom: 15px;
}

.consultation-info p {
  color: #606266;
  line-height: 1.6;
  margin-bottom: 20px;
}

.contact-info p {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.consultation-form {
  min-width: 200px;
}

@media (max-width: 768px) {
  .consultation-content {
    flex-direction: column;
    text-align: center;
  }
}

.attachment-list {
  margin-top: 10px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
</style>
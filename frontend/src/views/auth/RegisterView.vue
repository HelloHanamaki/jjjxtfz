<template>
  <div class="register-page">
    <div class="register-container">
      <div class="register-header">
        <el-icon size="40" color="#409EFF"><OfficeBuilding /></el-icon>
        <h2>企业注册</h2>
        <p>加入产业互联综合服务平台</p>
      </div>

      <el-steps :active="activeStep" finish-status="success" class="steps">
        <el-step title="账户信息" />
        <el-step title="企业信息" />
        <el-step title="完成注册" />
      </el-steps>

      <!-- 第一步：账户信息 -->
      <el-form
        v-show="activeStep === 0"
        ref="step1Ref"
        :model="form"
        :rules="step1Rules"
        class="register-form"
      >
        <el-form-item prop="phone">
          <el-input
            v-model="form.phone"
            placeholder="请输入手机号"
            size="large"
            :prefix-icon="Phone"
          />
        </el-form-item>

        <el-form-item prop="username">
          <el-input
            v-model="form.username"
            placeholder="请输入用户名"
            size="large"
            :prefix-icon="User"
          />
        </el-form-item>

        <el-form-item prop="password">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="请设置密码"
            size="large"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>

        <el-form-item prop="confirmPassword">
          <el-input
            v-model="form.confirmPassword"
            type="password"
            placeholder="请确认密码"
            size="large"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>

        <el-button
          type="primary"
          size="large"
          class="next-btn"
          @click="goToStep2"
        >
          下一步
        </el-button>
      </el-form>

      <!-- 第二步：企业信息 -->
      <el-form
        v-show="activeStep === 1"
        ref="step2Ref"
        :model="form"
        :rules="step2Rules"
        class="register-form"
      >
        <el-form-item prop="contact_name" label="联系人姓名">
          <el-input
            v-model="form.contact_name"
            placeholder="请输入联系人姓名"
            size="large"
          />
        </el-form-item>

        <el-form-item prop="company_name" label="公司名称">
          <el-input
            v-model="form.company_name"
            placeholder="请输入公司名称"
            size="large"
          />
        </el-form-item>

        <el-form-item prop="company_location" label="公司地点">
          <el-input
            v-model="form.company_location"
            placeholder="请输入公司地点"
            size="large"
          />
        </el-form-item>

        <el-form-item prop="unified_social_credit_code" label="社会统一信用代码">
          <el-input
            v-model="form.unified_social_credit_code"
            placeholder="请输入社会统一信用代码"
            size="large"
          />
        </el-form-item>

        <div class="form-actions">
          <el-button size="large" @click="activeStep = 0">上一步</el-button>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            @click="handleRegister"
          >
            提交注册
          </el-button>
        </div>
      </el-form>

      <!-- 第三步：完成 -->
      <div v-show="activeStep === 2" class="success-page">
        <el-icon size="80" color="#67C23A"><CircleCheck /></el-icon>
        <h3>注册成功！</h3>
        <p>您已成功注册产业互联综合服务平台</p>
        <el-button type="primary" size="large" @click="$router.push('/login')">
          去登录
        </el-button>
      </div>

      <div class="form-footer">
        <span>已有账户？</span>
        <el-link type="primary" @click="$router.push('/login')">立即登录</el-link>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { Phone, Lock, User } from '@element-plus/icons-vue'
import { authApi } from '@/api/auth'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const activeStep = ref(2)
const step1Ref = ref()
const step2Ref = ref()
const loading = ref(false)

const form = reactive({
  phone: '',
  password: '',
  confirmPassword: '',
  username: '',
  contact_name: '',
  company_name: '',
  company_location: '',
  unified_social_credit_code: ''
})

const validateConfirmPassword = (_rule: any, value: string, callback: any) => {
  if (value !== form.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const step1Rules = {
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确', trigger: 'blur' }
  ],
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 2, message: '用户名长度至少2位', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请设置密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
}

const step2Rules = {
  contact_name: [
    { required: true, message: '请输入联系人姓名', trigger: 'blur' }
  ],
  company_name: [
    { required: true, message: '请输入公司名称', trigger: 'blur' }
  ],
  company_location: [
    { required: true, message: '请输入公司地点', trigger: 'blur' }
  ],
  unified_social_credit_code: [
    { required: true, message: '请输入社会统一信用代码', trigger: 'blur' },
    { pattern: /^[A-Z0-9]{18}$/, message: '信用代码格式不正确', trigger: 'blur' }
  ]
}



const goToStep2 = () => {
  activeStep.value = 1
}

const handleRegister = async () => {
  if (!step1Ref.value || !step2Ref.value) return
  
  console.log('开始注册')
  console.log('表单数据:', form)
  
  try {
    // 验证第一步表单
    const validStep1 = await step1Ref.value.validate()
    console.log('第一步验证结果:', validStep1)
    
    // 验证第二步表单
    const validStep2 = await step2Ref.value.validate()
    console.log('第二步验证结果:', validStep2)
    
    if (validStep1 && validStep2) {
      loading.value = true
      console.log('开始调用注册API')
      const res = await authApi.register({
        phone: form.phone,
        password: form.password,
        password2: form.password,
        username: form.username,
        contact_name: form.contact_name,
        company_name: form.company_name,
        company_location: form.company_location,
        unified_social_credit_code: form.unified_social_credit_code
      })
      console.log('注册成功:', res)
      // 模拟注册成功，直接设置token
      userStore.setToken('mock-token')
      userStore.setUserInfo({ 
        phone: form.phone, 
        company_name: form.company_name, 
        contact_name: form.contact_name 
      })
      activeStep.value = 2
      console.log('切换到第三步')
    }
  } catch (error: any) {
    console.error('注册失败:', error)
    if (error.response) {
      console.error('响应数据:', error.response.data)
      console.error('响应状态:', error.response.status)
      console.error('响应头:', error.response.headers)
    } else if (error.request) {
      console.error('请求:', error.request)
    } else {
      console.error('错误信息:', error.message)
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 40px 20px;
}

.register-container {
  width: 100%;
  max-width: 520px;
  padding: 40px;
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
}

.register-header {
  text-align: center;
  margin-bottom: 30px;
}

.register-header h2 {
  font-size: 28px;
  color: #303133;
  margin: 20px 0 10px;
}

.register-header p {
  color: #909399;
  font-size: 14px;
}

.steps {
  margin-bottom: 40px;
}

.register-form {
  margin-top: 20px;
}

.sms-code-row {
  display: flex;
  gap: 12px;
}

.sms-input {
  flex: 1;
}

.next-btn {
  width: 100%;
  margin-top: 20px;
}

.form-actions {
  display: flex;
  justify-content: space-between;
  margin-top: 30px;
}

.success-page {
  text-align: center;
  padding: 40px 0;
}

.success-page h3 {
  font-size: 24px;
  color: #303133;
  margin: 20px 0 10px;
}

.success-page p {
  color: #606266;
  margin-bottom: 30px;
}

.form-footer {
  text-align: center;
  margin-top: 30px;
  color: #606266;
}
</style>

<template>
  <div class="register-container">
    <h2>用户注册</h2>
    <el-form :model="registerForm" :rules="rules" ref="registerForm" label-width="120px">
      <el-form-item label="手机号" prop="phone">
        <el-input v-model="registerForm.phone" placeholder="请输入手机号"></el-input>
      </el-form-item>
      <el-form-item label="密码" prop="password">
        <el-input v-model="registerForm.password" type="password" placeholder="请输入密码"></el-input>
      </el-form-item>
      <el-form-item label="确认密码" prop="password2">
        <el-input v-model="registerForm.password2" type="password" placeholder="请再次输入密码"></el-input>
      </el-form-item>
      <el-form-item label="用户名" prop="username">
        <el-input v-model="registerForm.username" placeholder="请输入用户名"></el-input>
      </el-form-item>
      <el-form-item label="联系人姓名" prop="contact_name">
        <el-input v-model="registerForm.contact_name" placeholder="请输入联系人姓名"></el-input>
      </el-form-item>
      <el-form-item label="公司名称" prop="company_name">
        <el-input v-model="registerForm.company_name" placeholder="请输入公司名称"></el-input>
      </el-form-item>
      <el-form-item label="公司地点" prop="company_location">
        <el-input v-model="registerForm.company_location" placeholder="请输入公司地点"></el-input>
      </el-form-item>
      <el-form-item label="社会统一信用代码" prop="unified_social_credit_code">
        <el-input v-model="registerForm.unified_social_credit_code" placeholder="请输入社会统一信用代码"></el-input>
      </el-form-item>
      <el-form-item label="企业类型" prop="company_type">
        <el-input v-model="registerForm.company_type" placeholder="请输入企业类型"></el-input>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="handleRegister">注册</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script>
import { authAPI } from '@/api/auth';

export default {
  name: 'Register',
  data() {
    return {
      registerForm: {
        phone: '',
        password: '',
        password2: '',
        username: '',
        contact_name: '',
        company_name: '',
        company_location: '',
        unified_social_credit_code: '',
        company_type: ''
      },
      rules: {
        phone: [{ required: true, message: '请输入手机号', trigger: 'blur' }],
        password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
        password2: [{ required: true, message: '请确认密码', trigger: 'blur' }],
        username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
        contact_name: [{ required: true, message: '请输入联系人姓名', trigger: 'blur' }],
        company_name: [{ required: true, message: '请输入公司名称', trigger: 'blur' }],
        unified_social_credit_code: [{ required: true, message: '请输入社会统一信用代码', trigger: 'blur' }]
      }
    };
  },
  methods: {
    async handleRegister() {
      try {
        const valid = await this.$refs.registerForm.validate();
        if (valid) {
          const response = await authAPI.register(this.registerForm);
          localStorage.setItem('token', response.access);
          localStorage.setItem('user', JSON.stringify(response.user));
          this.$message.success('注册成功');
          this.$router.push('/');
        }
      } catch (error) {
        this.$message.error('注册失败：' + (error.response?.data || '网络错误'));
      }
    }
  }
};
</script>

<style scoped>
.register-container {
  max-width: 500px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #eaeaea;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}
</style>
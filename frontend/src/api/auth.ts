import request from './request'

export interface RegisterData {
  phone: string
  password: string
  password2: string
  username: string
  contact_name: string
  company_name: string
  company_location: string
  unified_social_credit_code: string
}

export interface LoginData {
  phone: string
  password: string
}

export interface UpdateData {
  contact_name: string
  backup_phone: string
  company_location: string
  old_password: string
  new_password: string
}

export const authApi = {
  // 注册
  register(data: RegisterData) {
    return request.post('/auth/register/', data)
  },

  // 登录
  login(data: LoginData) {
    return request.post('/auth/login/', data)
  },

  // 获取用户信息
  getUserInfo() {
    return request.get('/auth/info/')
  },

  // 更新用户设置
  updateSettings(data: UpdateData) {
    return request.put('/auth/update/', data)
  }
}

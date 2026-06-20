<template>
  <div class="header">用户注册</div>
  <span @click="handleBack" class="back-btn">< 返回</span>
  <div class="register-container">
    <div class="avatar-section">
      <svg t="1781914057874" class="avatar" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1670" width="100" height="100">
        <path d="M512 192a152 152 0 1 1 0 304 152 152 0 0 1 0-304z m0 48a104 104 0 1 0 0 208 104 104 0 0 0 0-208z" p-id="1671"></path>
        <path d="M200 856c40-175.2 158.8-280 312-280s272 104.8 312 280h-49.6c-37.2-146.8-134.4-232-262.4-232s-225.2 85.2-262.4 232H200z" p-id="1672"></path>
      </svg>
      <p class="avatar-title">影视资讯</p>
    </div>
    
    <form class="register-form" @submit.prevent="handleRegister">
      <div class="form-item">
        <label>用户名</label>
        <input type="text" v-model="form.username" placeholder="请输入用户名" />
      </div>
      <div class="form-item">
        <label>密码</label>
        <input type="password" v-model="form.password" placeholder="请输入密码" />
      </div>
      <div class="form-item">
        <label>确认密码</label>
        <input type="password" v-model="form.confirmPassword" placeholder="请再次输入密码" />
      </div>
      
      <button type="submit" class="register-btn">注册</button>
    </form>
    
    <p class="login-link">
      已有账号？<router-link to="/login">去登录</router-link>
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { register } from '@/api/users'

const router = useRouter()

const form = ref({
  username: '',
  password: '',
  confirmPassword: ''
})

const handleBack = () => {
  router.back()
}

const handleRegister = async () => {
  if (!form.value.username) {
    ElMessage.warning('请输入用户名')
    return
  }
  if (!form.value.password) {
    ElMessage.warning('请输入密码')
    return
  }
  if (form.value.password !== form.value.confirmPassword) {
    ElMessage.warning('两次输入的密码不一致')
    return
  }
  
  try {
    const response = await register({
      username: form.value.username,
      password: form.value.password
    })
    if (response.code === 200) {
      ElMessage.success('注册成功')
      router.push('/browse')
    } else {
      ElMessage.error(response.msg || '注册失败')
    }
  } catch (error) {
    ElMessage.error('网络错误，请稍后重试')
  }
}
</script>

<style scoped>
.register-container {
  min-height: 100vh;
  padding: 0 20px;
}

.header {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    height: 5vh;
    text-align: center;
    font-size: 14px;
    font-weight: bold;
    font-family: 'Courier New', Courier, monospace;
    color: #333;
    background-color: #f5f5f5;
  }
  .back-btn {
    position: fixed;
    left: 10px;
    top: 10px;
    font-size: 16px;
    color: #3ccc7a;
    cursor: pointer;
  }

.title {
  font-size: 18px;
  font-weight: bold;
}

.avatar-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px 0;
}

.avatar {
  background-color: #e8f4fc;
  border-radius: 50%;
  padding: 10px;
}

.avatar-title {
  margin-top: 20px;
  font-size: 18px;
  font-weight: bold;
}

.register-form {
  background-color: #ffffff;
  border-radius: 12px;
  padding: 20px;
}

.form-item {
  display: flex;
  flex-direction: column;
  margin-bottom: 20px;
}

.form-item label {
  font-size: 14px;
  color: #666666;
  margin-bottom: 8px;
}

.form-item input {
  height: 44px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 0 15px;
  font-size: 14px;
  outline: none;
}

.form-item input:focus {
  border-color: #4a90d9;
}

.register-btn {
  width: 100%;
  height: 48px;
  background-color: #4a90d9;
  color: #ffffff;
  border: none;
  border-radius: 24px;
  font-size: 16px;
  font-weight: bold;
  margin-top: 10px;
}

.login-link {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
  color: #666666;
}

.login-link a {
  color: #4a90d9;
  text-decoration: none;
}
</style>
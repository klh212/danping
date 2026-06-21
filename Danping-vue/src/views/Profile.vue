<template>
  <div class="my-container">
    <div class="header">
      <span>我的</span>
    </div>
    <div class="user-card">
      <div class="avatar">
        <img v-if="authStore.userInfo.avatar" :src="authStore.userInfo.avatar" alt="头像" class="avatar-img" />
        <svg v-else t="1781914057874" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1670" width="80" height="80"><path d="M512 192a152 152 0 1 1 0 304 152 152 0 0 1 0-304z m0 48a104 104 0 1 0 0 208 104 104 0 0 0 0-208z" p-id="1671"></path><path d="M200 856c40-175.2 158.8-280 312-280s272 104.8 312 280h-49.6c-37.2-146.8-134.4-232-262.4-232s-225.2 85.2-262.4 232H200z" p-id="1672"></path></svg>
      </div>
      <div class="user-info">
        <p class="username">{{ authStore.userInfo.username || '未登录' }}</p>
        <p class="bio" v-if="authStore.userInfo.bio">{{ authStore.userInfo.bio }}</p>
        <div class="buttons" v-if="!authStore.isLoggedIn">
          <span class="btn-login" @click="goToLogin">去登录</span>
          <span class="btn-register" @click="goToRegister">去注册</span>
        </div>
        <div class="buttons" v-else>
          <span class="btn-logout" @click="handleLogout">退出登录</span>
        </div>
      </div>
    </div>
    <div class="menu-list">
      <div class="menu-item" @click="goToFavorites">
        <span>我的收藏</span>
        <svg class="arrow" viewBox="0 0 24 24" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/></svg>
      </div>
      <div class="menu-item" @click="goToViewHistory">
        <span>浏览历史</span>
        <svg class="arrow" viewBox="0 0 24 24" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/></svg>
      </div>
      <div class="menu-item">
        <span>消息通知</span>
        <svg class="arrow" viewBox="0 0 24 24" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/></svg>
      </div>
      <div class="menu-item" @click="goToSettings">
        <span>设置</span>
        <svg class="arrow" viewBox="0 0 24 24" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/></svg>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const goToLogin = () => {
  router.push('/login')
}

const goToRegister = () => {
  router.push('/register')
}

const handleLogout = () => {
  authStore.logout()
  ElMessage.success('退出登录成功')
}

const goToSettings = () => {
  router.push('/settings')
}

const goToFavorites = () => {
  router.push('/favorites')
}

const goToViewHistory = () => {
  router.push('/view-history')
}
</script>

<style scoped>
.my-container {
  min-height: 100vh;

  padding-bottom: 60px;
}

.header {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 5vh;
  text-align: center;
  font-size: 20px;
  font-weight: bold;
  font-family: 'Courier New', Courier, monospace;
  color: #333;
  background-color: #f5f5f5;
}



.user-card {
  margin: 15px;
  background: #3ccc7a;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
}

.avatar {
  margin-right: 20px;
}

.avatar-img {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
}

.avatar svg {
  background-color: #ffffff;
  border-radius: 50%;
  padding: 5px;
}

.user-info {
  
  flex: 1;
}

.username {
  color: #ffffff;
  font-size: 18px;
  font-weight: bold;
  margin: 0 0 5px 10px;
}

.bio {
  color: rgba(255, 255, 255, 0.8);
  font-size: 12px;
  margin: 0 0 10px 10px;
}

.buttons {
  display: flex;
  gap: 10px;
}

.btn-login,
.btn-register {
  padding: 5px 15px;
  border-radius: 20px;
  font-size: 12px;
}

.btn-login {
  background-color: rgba(255, 255, 255, 0.3);
  color: #ffffff;
}

.btn-register {
  background-color: #ffffff;
  color: #4a90d9;
}

.btn-logout {
  background-color: rgba(255, 255, 255, 0.3);
  color: #ffffff;
  padding: 5px 15px;
  border-radius: 20px;
  font-size: 12px;
}

.menu-list {
  margin: 15px;
  background-color: #ffffff;
  border-radius: 12px;
  overflow: hidden;
}

.menu-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  border-bottom: 1px solid #f0f0f0;
  color: #333333;
  font-size: 15px;
}

.menu-item:last-child {
  border-bottom: none;
}

.arrow {
  color: #cccccc;
}
</style>

﻿﻿﻿<template>
  <!-- 头部 -->
  <div class="header">设置</div>
  <span @click="goBack" class="back-btn">< 返回</span>

  <div class="settings-container">
    
    <div class="content">
      <div class="info-item avatar-item" @click="editAvatar">
        <span class="label">头像</span>
        <img v-if="authStore.userInfo.avatar" :src="authStore.userInfo.avatar" alt="头像" class="avatar-img" />
        <svg v-else class="avatar-svg" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1670" width="60" height="60">
          <path d="M512 192a152 152 0 1 1 0 304 152 152 0 0 1 0-304z m0 48a104 104 0 1 0 0 208 104 104 0 0 0 0-208z" p-id="1671"></path>
          <path d="M200 856c40-175.2 158.8-280 312-280s272 104.8 312 280h-49.6c-37.2-146.8-134.4-232-262.4-232s-225.2 85.2-262.4 232H200z" p-id="1672"></path>
        </svg>
      </div>
      <div class="info-item">
        <span class="label">用户名</span>
        <span class="value">{{ authStore.userInfo.username || "未登录" }}</span>
      </div>
      <div class="info-item">
        <span class="label">账号ID</span>
        <span class="value">ID: {{ authStore.userInfo.id || "N/A" }}</span>
      </div>
      <div class="info-item arrow-item" @click="editBio">
        <span class="label">个人简介</span>
        <div class="value-wrap">
          <span class="value">{{ authStore.userInfo.bio || "这个人很懒，什么都没留下" }}</span>
          <svg class="arrow" viewBox="0 0 24 24" width="16" height="16">
            <path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/>
          </svg>
        </div>
      </div>
      <div class="info-item arrow-item" @click="goToChangePassword">
        <span class="label">修改密码</span>
        <svg class="arrow" viewBox="0 0 24 24" width="16" height="16">
          <path fill="none" stroke="currentColor" stroke-width="2" d="M9 18l6-6-6-6"/>
        </svg>
      </div>
    </div>
    <div class="bio-modal" v-if="showBioModal" @click="closeBioModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <span>编辑个人简介</span>
          <span @click="closeBioModal" class="close-btn">×</span>
        </div>
        <textarea v-model="bioText" class="bio-textarea" placeholder="请输入个人简介"></textarea>
        <button @click="saveBio" class="save-btn">保存</button>
      </div>
    </div>

    <div class="bio-modal" v-if="showAvatarModal" @click="closeAvatarModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <span>修改头像</span>
          <span @click="closeAvatarModal" class="close-btn">×</span>
        </div>
        <input v-model="avatarUrl" class="bio-textarea" placeholder="请输入图片URL" />
        <button @click="saveAvatar" class="save-btn">保存</button>
      </div>
    </div>

    <div class="bio-modal" v-if="showPasswordModal" @click="closePasswordModal">
      <div class="modal-content password-modal" @click.stop>
        <div class="modal-header">
          <span>修改密码</span>
          <span @click="closePasswordModal" class="close-btn">×</span>
        </div>
        <div class="password-form">
          <div class="form-item">
            <label>当前密码:</label>
            <input v-model="oldPassword" type="password" class="password-input" placeholder="请输入当前密码" />
          </div>
          <div class="form-item">
            <label>新密码:</label>
            <input v-model="newPassword" type="password" class="password-input" placeholder="请输入新密码" />
          </div>
          <div class="form-item">
            <label>确认密码:</label>
            <input v-model="confirmPassword" type="password" class="password-input" placeholder="请再次输入新密码" />
          </div>
        </div>
        <div class="password-actions">
          <button @click="closePasswordModal" class="cancel-btn">取消</button>
          <button @click="savePassword" class="confirm-btn">确认</button>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup>
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import { ElMessage } from "element-plus"
import { useAuthStore } from "@/stores/auth"
import { updateUserInfo, changePassword } from "@/api/users"
const router = useRouter()
const authStore = useAuthStore()
const showBioModal = ref(false)
const bioText = ref("")
const showAvatarModal = ref(false)
const avatarUrl = ref("")
const showPasswordModal = ref(false)
const oldPassword = ref("")
const newPassword = ref("")
const confirmPassword = ref("")
const goBack = () => {
  router.back()
}
const editBio = () => {
  if (!authStore.isLoggedIn) {
    ElMessage.warning("请先登录")
    return
  }
  bioText.value = authStore.userInfo.bio || ""
  showBioModal.value = true
}
const closeBioModal = () => {
  showBioModal.value = false
}
const editAvatar = () => {
  if (!authStore.isLoggedIn) {
    ElMessage.warning("请先登录")
    return
  }
  avatarUrl.value = authStore.userInfo.avatar || ""
  showAvatarModal.value = true
}
const closeAvatarModal = () => {
  showAvatarModal.value = false
}
const saveAvatar = async () => {
  try {
    const res = await updateUserInfo({ avatar: avatarUrl.value, bio: authStore.userInfo.bio || "" })
    if (res.code === 200) {
      authStore.userInfo.avatar = res.data.userInfo.avatar
      localStorage.setItem("userInfo", JSON.stringify(authStore.userInfo))
      ElMessage.success("保存成功")
    } else {
      ElMessage.error(res.msg || "保存失败")
    }
  } catch (error) {
    ElMessage.error("保存失败")
  }
  closeAvatarModal()
}
const saveBio = async () => {
  try {
    const res = await updateUserInfo({ bio: bioText.value, avatar: authStore.userInfo.avatar || "" })
    if (res.code === 200) {
      authStore.userInfo.bio = res.data.userInfo.bio
      localStorage.setItem("userInfo", JSON.stringify(authStore.userInfo))
      ElMessage.success("保存成功")
    } else {
      ElMessage.error(res.msg || "保存失败")
    }
  } catch (error) {
    ElMessage.error("保存失败")
  }
  closeBioModal()
}
const goToChangePassword = () => {
  if (!authStore.isLoggedIn) {
    ElMessage.warning("请先登录")
    return
  }
  showPasswordModal.value = true
}
const closePasswordModal = () => {
  showPasswordModal.value = false
  oldPassword.value = ""
  newPassword.value = ""
  confirmPassword.value = ""
}
const savePassword = async () => {
  if (!oldPassword.value) {
    ElMessage.warning("请输入当前密码")
    return
  }
  if (!newPassword.value) {
    ElMessage.warning("请输入新密码")
    return
  }
  if (newPassword.value !== confirmPassword.value) {
    ElMessage.warning("两次输入的新密码不一致")
    return
  }
  try {
    const res = await changePassword({ oldPassword: oldPassword.value, newPassword: newPassword.value })
    if (res.code === 200) {
      ElMessage.success("密码修改成功，请重新登录")
      closePasswordModal()
      authStore.logout()
      router.push('/login')
    } else {
      ElMessage.error(res.msg || "密码修改失败")
    }
  } catch (error) {
    ElMessage.error("密码修改失败")
  }
}
onMounted(() => {
  if (!authStore.isLoggedIn) {
    router.push("/login")
  }
})
</script>
<style scoped>
.settings-container {
  min-height: 100vh;
  background-color: #f5f5f5;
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
.content {
  padding: 15px;
}
.info-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  background-color: #ffffff;
  margin-bottom: 10px;
  border-radius: 12px;
}
.avatar-item {
  align-items: center;
}
.label {
  font-size: 15px;
  color: #666;
}
.value {
  font-size: 15px;
  color: #333;
}
.value-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}
.avatar-img {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  object-fit: cover;
}
.avatar-svg {
  background-color: #e8f4fc;
  border-radius: 50%;
  padding: 5px;
}
.arrow-item {
  cursor: pointer;
}
.arrow {
  color: #ccc;
}
.bio-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}
.modal-content {
  width: 80%;
  background-color: #ffffff;
  border-radius: 12px;
  padding: 20px;
}
.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  font-size: 18px;
  font-weight: bold;
}
.close-btn {
  font-size: 24px;
  color: #999;
  cursor: pointer;
}
.bio-textarea {
  width: 100%;
  height: 100px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 10px;
  font-size: 14px;
  resize: none;
  outline: none;
}
.save-btn {
  width: 100%;
  height: 44px;
  background-color: #4a90d9;
  color: #ffffff;
  border: none;
  border-radius: 22px;
  margin-top: 20px;
  font-size: 16px;
}
.password-modal {
  width: 90%;
}
.password-form {
  margin-top: 10px;
}
.form-item {
  margin-bottom: 15px;
}
.form-item label {
  display: block;
  font-size: 14px;
  color: #666;
  margin-bottom: 8px;
}
.password-input {
  width: 100%;
  height: 40px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 0 10px;
  font-size: 14px;
  outline: none;
  box-sizing: border-box;
}
.password-actions {
  display: flex;
  justify-content: space-between;
  margin-top: 20px;
}
.cancel-btn, .confirm-btn {
  width: 48%;
  height: 44px;
  border: none;
  border-radius: 22px;
  font-size: 16px;
}
.cancel-btn {
  background-color: #f0f0f0;
  color: #666;
}
.confirm-btn {
  background-color: #3ccc7a;
  color: #ffffff;
}
</style>

<template>
  <!-- 头部 -->
  <div class="header">资讯详情</div>
  <span @click="handleBack" class="back-btn">< 返回</span>
  <div class="detail-container">
    <div class="detail-title">
    <div style="font-weight: bold ; font-size: 24px;">{{ news.title }}</div>
    <!-- 收藏 -->
    <button class="favorite-btn" :class="{ 'favorited': isFavorited }" @click="handleFavorite">
      <svg t="1781927201281" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="2570" width="40" height="40"><path d="M512 168l100 220 240 24-180 160 52 240-212-124-212 124 52-240-180-160 240-24 100-220z m0 121.6l-66.8 146.8-161.6 16.4 120.8 107.2-34.8 160.8 142.4-83.2 142.4 83.2-34.8-160.8 120.8-107.2-161.6-16.4L512 289.6z" p-id="2571"></path></svg>
    </button>
    </div>
    <div class="detail-meta">
      <span>{{ news.publisher }}</span>
      <span>{{ news.createTime }}</span>
      <span>{{ news.readCount }} 阅读</span>
    </div>
    <div class="detail-image">
      <img :src="news.image" alt="新闻图片">
    </div>
    <div class="detail-content">
      <p>{{ news.content }}</p>
    </div>
    <div class="line"></div>
    <!-- 相关推荐 -->
    <div>
      <div style="font-weight: bold ; font-size: 14px; padding: 0 20px;">相关推荐</div>
      <div v-for="item in news.relatedNews" :key="item.id" class="related-item">
        <div class="related-image">
          <img :src="item.image" alt="相关图片">
        </div>
        <div class="related-content">
          <div class="related-title">{{ item.title }}</div>
        </div>
      </div>
    </div>
  </div>
  
</template>
<script setup>
import { getNewsDetail as getNewsDetailApi } from '@/api/news'
import { checkFavorite, addFavorite, removeFavorite } from '@/api/favorite'
import { addViewHistory } from '@/api/view_history'
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const isFavorited = ref(false)

const news = ref({})
const getNewsDetail = async () => {
  const res = await getNewsDetailApi(route.params.id)
  if (res.code === 200) {
    news.value = res.data
  }
}

const checkFavoriteStatus = async () => {
  try {
    const res = await checkFavorite(route.params.id)
    if (res.code === 200) {
      isFavorited.value = res.data
    }
  } catch (error) {
    console.error('检查收藏状态失败', error)
  }
}

const handleFavorite = async () => {
  if (isFavorited.value) {
    try {
      const res = await removeFavorite(route.params.id)
      if (res.code === 200) {
        isFavorited.value = false
        ElMessage.success('取消收藏成功')
      } else {
        ElMessage.error(res.msg || '取消收藏失败')
      }
    } catch (error) {
      ElMessage.error('取消收藏失败')
    }
  } else {
    try {
      const res = await addFavorite(route.params.id)
      if (res.code === 200) {
        isFavorited.value = true
        ElMessage.success('收藏成功')
      } else {
        ElMessage.error(res.msg || '收藏失败')
      }
    } catch (error) {
      ElMessage.error('收藏失败')
    }
  }
}

const handleBack = () => {
  router.back()
}

const recordView = async () => {
  try {
    await addViewHistory(route.params.id)
  } catch (error) {
    // 未登录或添加浏览记录失败不影响页面展示
    console.error('添加浏览记录失败', error)
  }
}

onMounted(() => {
  getNewsDetail()
  checkFavoriteStatus()
  recordView()
})
</script>

<style scoped>
  .detail-container {
    height: 95vh;
    overflow-y: scroll;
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
  .detail-title {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    height: 8vh;
    text-align: center;
    padding: 0 20px;
    font-size: 20px;
    font-weight: bold;
    color: #333;


  }
  .detail-title div {
    margin-right: 10px;
  }
  .favorite-btn {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 35px;
    height: 35px;
    border: 1px solid #ccc;
    border-radius: 50%;  /* 圆形 */
    background-color: #f5f5f5;
  }
  .favorite-btn.favorited {
    border-color: #3ccc7a;
    background-color: #3ccc7a;
  }
  .favorite-btn.favorited svg {
    fill: #ffffff;
  }
  .detail-meta {
    display: flex;

    gap: 10px;
    width: 100%;
    height: 5vh;
    text-align: center;
    padding: 0 20px;
    font-size: 12px;
    font-weight: bold;
    font-family: 'Courier New', Courier, monospace;
    color: #9a9595;
  }
  .detail-image {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    height: 30vh;
    padding: 0 20px;
    font-size: 12px;
    font-weight: bold;
    font-family: 'Courier New', Courier, monospace;
    color: #9a9595;
  }
  .detail-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
  .detail-content {
    display: flex;
    margin-top: 20px;
    width: 100%;
    height: auto;
    padding: 0 20px;
    font-size: 14px;
    font-weight: bold;
    color: #121111;
  }
  .line {
    margin: 10px auto;
    width: 90%;
    height: 6px;
    border-radius: 5px;
    background-color: #d7d1d15d;
  }
  .related-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    height: 10vh;
    padding: 0 20px;
    font-size: 12px;
    font-weight: bold;
    font-family: 'Courier New', Courier, monospace;
    color: #9a9595;

  }
  .related-image {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 10vh;
    height: 10vh;
  }
  .related-image img {
    width: 100%;
    height: 90%;
    border-radius: 10px;
    object-fit: cover;
  }
  .related-content {
    display: flex;
    flex-direction: column;
    justify-content: center;
    width: 80%;
    height: 100%;
    padding: 0 20px;
  }
  .related-title {
    font-size: 14px;
    font-weight: bold;
    color: #121111;
  }
</style>
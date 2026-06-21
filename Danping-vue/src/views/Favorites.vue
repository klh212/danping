<template>
    <!-- 头部 -->
    <div class="header">
        <span @click="goBack" class="back-btn">
            < 返回
        </span>
        <span class="title">我的收藏</span>
        <span @click="clearAll" class="clear-btn">清空</span>
    </div>
    <div class="favorites-container">
        <!-- 内容区域 -->
        <div class="content">
            <!-- 收藏列表为空 -->
            <div v-if="favoritesList.length === 0" class="empty-state">
                <svg viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" width="80" height="80">
                    <path d="M512 128c-212.992 0-384 171.008-384 384s171.008 384 384 384 384-171.008 384-384-171.008-384-384-384z m0 64c176.448 0 320 143.552 320 320s-143.552 320-320 320-320-143.552-320-320 143.552-320 320-320z m180.224 256c12.288 0 22.272-9.984 22.272-22.272 0-12.288-9.984-22.272-22.272-22.272-12.288 0-22.272 9.984-22.272 22.272 0 12.288 9.984 22.272 22.272 22.272z m-180.224 32c-66.496 0-120-53.504-120-120s53.504-120 120-120 120 53.504 120 120-53.504 120-120 120z m0-192c-39.744 0-72 32.256-72 72s32.256 72 72 72 72-32.256 72-72-32.256-72-72-72z" fill="#ccc"/>
                </svg>
                <p>暂无收藏</p>
            </div>

            <!-- 收藏卡片列表 -->
            <div v-else>
                <div class="fav-card" v-for="item in favoritesList" :key="item.id" @click="goToDetail(item.id)">
                    <div class="fav-image">
                        <img :src="item.image" alt="">
                    </div>
                    <div class="fav-content">
                        <h3>{{ item.title }}</h3>
                        <p class="publisher">{{ item.publisher }} {{ item.publishTime }}</p>
                        <p class="collect-time">收藏时间: {{ item.favoriteTime }}</p>
                    </div>
                    <span @click.stop="removeFavorite(item.id)" class="remove-btn">
                        <svg viewBox="0 0 24 24" width="20" height="20">
                            <circle cx="12" cy="12" r="10" fill="#ff4d4f"/>
                            <path fill="white" d="M15 9l-6 6M9 9l6 6"/>
                        </svg>
                    </span>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getFavoriteList, removeFavorite as removeFavoriteApi, clearAllFavorites } from '@/api/favorite'

const router = useRouter()
const favoritesList = ref([])

const goBack = () => {
    router.back()
}

const goToDetail = (id) => {
    router.push(`/browse/detail/${id}`)
}

const clearAll = async () => {
    if (favoritesList.value.length === 0) {
        ElMessage.info('暂无收藏')
        return
    }
    try {
        await ElMessageBox.confirm(
            '确定要清空所有收藏吗？',
            '提示',
            {
                confirmButtonText: '确定',
                cancelButtonText: '取消',
                type: 'warning'
            }
        )
        const res = await clearAllFavorites()
        if (res.code === 200) {
            favoritesList.value = []
            ElMessage.success(res.msg || '已清空所有收藏')
        } else {
            ElMessage.error(res.msg || '清空失败')
        }
    } catch (error) {
        if (error !== 'cancel') {
            ElMessage.error('清空失败')
        }
    }
}

const loadFavorites = async () => {
    try {
        const res = await getFavoriteList(1, 100)
        if (res.code === 200) {
            favoritesList.value = res.data.list
        } else {
            ElMessage.error(res.msg || '获取收藏列表失败')
        }
    } catch (error) {
        ElMessage.error('获取收藏列表失败')
    }
}

const removeFavorite = async (id) => {
    try {
        const res = await removeFavoriteApi(id)
        if (res.code === 200) {
            favoritesList.value = favoritesList.value.filter(item => item.id !== id)
            ElMessage.success('已取消收藏')
        } else {
            ElMessage.error(res.msg || '取消收藏失败')
        }
    } catch (error) {
        ElMessage.error('取消收藏失败')
    }
}

onMounted(() => {
    loadFavorites()
})
</script>

<style scoped>
.favorites-container {
    min-height: 100vh;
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

.clear-btn {
    position: fixed;
    right: 10px;
    top: 10px;
    color: #999;
    font-size: 14px;
    cursor: pointer;
}

.content {
    padding: 15px;
}

.empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 60px 20px;
    color: #999;
}

.empty-state p {
    margin-top: 16px;
    font-size: 14px;
}

.fav-card {
    display: flex;
    align-items: center;
    background-color: #ffffff;
    padding: 12px;
    margin-bottom: 10px;
    border-radius: 12px;
    position: relative;
}

.fav-image {
    width: 80px;
    height: 80px;
    flex-shrink: 0;
    overflow: hidden;
    border-radius: 8px;
}

.fav-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.fav-content {
    flex: 1;
    padding: 0 12px;
    min-width: 0;
}

.fav-content h3 {
    font-size: 15px;
    font-weight: 500;
    color: #333;
    margin: 0 0 8px 0;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    line-height: 1.5;
}

.publisher {
    font-size: 12px;
    color: #999;
    margin: 0 0 4px 0;
}

.collect-time {
    font-size: 12px;
    color: #ccc;
    margin: 0;
}

.remove-btn {
    position: absolute;
    right: 12px;
    top: 50%;
    transform: translateY(-50%);
    cursor: pointer;
    padding: 4px;
}
</style>
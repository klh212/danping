<template>
    <!-- 头部 -->
    <div class="header">
        <span @click="goBack" class="back-btn">
            < 返回
        </span>
        <span class="title">浏览历史</span>
        <span @click="clearAll" class="clear-btn">清空</span>
    </div>
    <div class="history-container">
        <!-- 内容区域 -->
        <div class="content">
            <!-- 历史列表为空 -->
            <div v-if="historyList.length === 0" class="empty-state">
                <svg viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" width="80" height="80">
                    <path d="M512 128c-212.992 0-384 171.008-384 384s171.008 384 384 384 384-171.008 384-384-171.008-384-384-384z m0 64c176.448 0 320 143.552 320 320s-143.552 320-320 320-320-143.552-320-320 143.552-320 320-320z m180.224 256c12.288 0 22.272-9.984 22.272-22.272 0-12.288-9.984-22.272-22.272-22.272-12.288 0-22.272 9.984-22.272 22.272 0 12.288 9.984 22.272 22.272 22.272z m-180.224 32c-66.496 0-120-53.504-120-120s53.504-120 120-120 120 53.504 120 120-53.504 120-120 120z m0-192c-39.744 0-72 32.256-72 72s32.256 72 72 72 72-32.256 72-72-32.256-72-72-72z" fill="#ccc"/>
                </svg>
                <p>暂无浏览记录</p>
            </div>

            <!-- 历史卡片列表 -->
            <div v-else>
                <div class="hist-card" v-for="item in historyList" :key="item.id" @click="goToDetail(item.id)">
                    <div class="hist-image">
                        <img :src="item.image" alt="">
                    </div>
                    <div class="hist-content">
                        <h3>{{ item.title }}</h3>
                        <p class="publisher">{{ item.publisher }} {{ item.publishTime }}</p>
                        <p class="view-time">浏览时间: {{ item.viewTime }}</p>
                    </div>
                    <span @click.stop="removeHistory(item.id)" class="remove-btn">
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
import { getViewHistoryList, removeViewHistory as removeViewHistoryApi, clearAllViewHistory } from '@/api/view_history'

const router = useRouter()
const historyList = ref([])

const goBack = () => {
    router.back()
}

const goToDetail = (id) => {
    router.push(`/browse/detail/${id}`)
}

const clearAll = async () => {
    if (historyList.value.length === 0) {
        ElMessage.info('暂无浏览记录')
        return
    }
    try {
        await ElMessageBox.confirm(
            '确定要清空所有浏览记录吗？',
            '提示',
            {
                confirmButtonText: '确定',
                cancelButtonText: '取消',
                type: 'warning'
            }
        )
        const res = await clearAllViewHistory()
        if (res.code === 200) {
            historyList.value = []
            ElMessage.success(res.msg || '已清空所有浏览记录')
        } else {
            ElMessage.error(res.msg || '清空失败')
        }
    } catch (error) {
        if (error !== 'cancel') {
            ElMessage.error('清空失败')
        }
    }
}

const loadHistory = async () => {
    try {
        const res = await getViewHistoryList(1, 100)
        if (res.code === 200) {
            historyList.value = res.data.list
        } else {
            ElMessage.error(res.msg || '获取浏览记录失败')
        }
    } catch (error) {
        ElMessage.error('获取浏览记录失败')
    }
}

const removeHistory = async (id) => {
    try {
        const res = await removeViewHistoryApi(id)
        if (res.code === 200) {
            historyList.value = historyList.value.filter(item => item.id !== id)
            ElMessage.success('已删除浏览记录')
        } else {
            ElMessage.error(res.msg || '删除失败')
        }
    } catch (error) {
        ElMessage.error('删除失败')
    }
}

onMounted(() => {
    loadHistory()
})
</script>

<style scoped>
.history-container {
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

.hist-card {
    display: flex;
    align-items: center;
    background-color: #ffffff;
    padding: 12px;
    margin-bottom: 10px;
    border-radius: 12px;
    position: relative;
}

.hist-image {
    width: 80px;
    height: 80px;
    flex-shrink: 0;
    overflow: hidden;
    border-radius: 8px;
}

.hist-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.hist-content {
    flex: 1;
    padding: 0 12px;
    min-width: 0;
}

.hist-content h3 {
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

.view-time {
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

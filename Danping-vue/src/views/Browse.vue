<template>
    <!-- 头部 -->
    <div class="header">影视资讯</div>
    <!-- 分类 -->
     <div class="category">
        <div class="category-item"></div>
        <span class="active">全部</span>
        <span>科幻</span>
        <span>爱情</span>
        <span>动作</span>
        <span>其他</span>
        <span>更多</span>
     </div>
    <!-- 内容区域 -->
    <div class="content">
        <!-- 资讯卡片 -->
        <div class="news-card" @click="handleClick(item)" v-for="item in newsList" :key="item.id">
                <div class="news-content">
                <h3>{{ item.title }}</h3>
                <p style="font-size: 14px;">{{item.description }}</p>
                <div class="meta">
                    <span>{{ item.publisher }}</span>
                    <span>{{ item.readCount }} 阅读量</span>
                </div>
            </div>
            <div class="news-image">
                <img :src="item.image" alt="">
            </div>
        </div>
        <!-- 加载提示 -->
        <div v-if="loading" class="tip">正在加载更多...</div>
        <div v-if="!hasMore && newsList.length" class="tip">没有更多新闻了</div>
      
    </div>
</template>
<script setup>
import { onMounted, ref } from 'vue'
import { getNewsList as getNewsListApi } from '@/api/news'
import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()  
    // 6条新闻
    const newsList = ref([]);
    // 当前页码
    const pageNum = ref(1)
    // 每页条数
    const pageSize = ref(6)
    // 是否正在加载锁，防止多次同时请求
    const loading = ref(false)
    // 是否还有下一页
    const hasMore = ref(true)
    const currentCategory = ref("全部")

    const handleClick = (item) => {
        router.push({
            path: "/browse/detail/" + item.id,
        })
    }
    //获取新闻列表
    const getNewsList = async (isReset = false) => {
    if (loading.value) return
    if (!hasMore.value && !isReset) return
    loading.value = true

    // 统一用全局保存的分类
    const params = {
        category: currentCategory.value,
        pageNum: pageNum.value,
        pageSize: pageSize.value,
    }
    try {
        // 添加短暂延迟，确保loading状态能被渲染显示
        await new Promise(resolve => setTimeout(resolve, 500))
        const res = await getNewsListApi(params);
        hasMore.value = res.data.hasMore
        if (isReset) {
        newsList.value = res.data.list
        } else {
        newsList.value.push(...res.data.list)
        }
    } catch (err) {
        console.error("加载新闻失败", err)
    } finally {
        loading.value = false
    }
    }


onMounted(() => {
  // 初始化加载全部
  getNewsList(true)

  const categoryWrap = document.querySelector(".category");
  const line = document.querySelector(".category-item");
  categoryWrap.addEventListener("click", (e) => {
    if(e.target.tagName !== "SPAN") return
    const text = e.target.textContent.trim()
    // 更新全局选中分类
    currentCategory.value = text

    // 切换激活样式
    document.querySelector(".active")?.classList.remove("active")
    e.target.classList.add("active")
    line.style.transform = `translateX(${e.target.offsetLeft-20}px)`

    // 切换分类重置分页
    pageNum.value = 1
    hasMore.value = true
    getNewsList(true)
    });

    // 滚动加载
    const contentBox = document.querySelector(".content")
    let scrollTimer = null
    contentBox.addEventListener("scroll", () => {
        clearTimeout(scrollTimer)
        scrollTimer = setTimeout(() => {
        const { scrollTop, scrollHeight, clientHeight } = contentBox
        const isBottom = scrollTop + clientHeight >= scrollHeight - 50
        if (isBottom && hasMore.value && !loading.value) {
            pageNum.value += 1
            // 滚动加载
            getNewsList()
        }
        }, 100)
    })
    })
</script>

<style scoped>

.tip {
  text-align: center;
  padding: 16px;
  color: #999;
}
.content{
    flex: 1;
    height: 84vh;
    overflow-y: auto;
    scrollbar-color: #3cc176 #f5f5f5;
}
.active{
    color: #3cc176;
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
.category {
    position: relative;
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    height: 4vh;
    text-align: center;
    font-size: 14px;
    padding: 0 20px;
    font-weight: bold;
    font-family: 'Segoe UI';
    color: #333;
    background-color: #f5f5f5;
}
.category-item{
    content: "";
    position: absolute;
    bottom: 0;
    left: 20px;
    width: 28px;
    height: 4px;
    background-color: #3cc176;
    transition: all 0.2s ease-in-out;
}
.news-card {
    display: flex;
    width: 100%;
    height: 14vh;
    background-color: #fff;
    margin-bottom: 3px;
}
.news-content {
    width: 70%;
    height: 100%;
    padding: 10px;
}
.meta {
    display: flex;
    align-items: center;
    gap: 20px;
    width: 100%;
    height: 4vh;
    font-size: 12px;
    font-family: "Noto Sans SC", sans-serif;
    color: #7d7979;
}

.news-image {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 50%;
    height: 100%;

}
.news-image img {
    width: 80%;
    height: 80%;
}

</style>

<template>
  <!-- 头部 -->
  <div class="header">
    <span class="title">AI 客服</span>
  </div>
  <div class="ai-container">
    
    <!-- 消息列表 -->
    <div class="message-list" ref="messageList">
      <!-- 欢迎消息 -->
      <div class="message-item bot-message">
        <div class="message-content">
          <p>你好！我是AI客服，有什么可以帮助你的吗？</p>
        </div>
      </div>
      
      <!-- 对话消息 -->
      <div 
        v-for="(msg, index) in messages" 
        :key="index"
        class="message-item"
        :class="{ 'user-message': msg.isUser, 'bot-message': !msg.isUser }"
      >
        <div class="message-content">
          <p v-html="formatMessage(msg.content)"></p>
        </div>
      </div>
    </div>
    
    <!-- 输入框 -->
    <div class="input-area">
      <input 
        v-model="inputMessage"
        @keyup.enter="sendMessage"
        type="text" 
        class="input-box" 
        placeholder="请输入问题..."
        :disabled="isLoading"
      />
      <button 
        class="send-btn" 
        @click="sendMessage"
        :disabled="isLoading"
      >
        <span v-if="isLoading" class="typing-indicator">
          <span></span><span></span><span></span>
        </span>
        <span v-else>发送</span>
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue'
import { ElMessage } from 'element-plus'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const messages = ref([])
const inputMessage = ref('')
const isLoading = ref(false)
const messageList = ref(null)

const formatMessage = (content) => {
  // 处理转义的换行符：先把 \\n 转换为 \n，再转换为 <br>
  return content.replace(/\\n/g, '\n').replace(/\n/g, '<br>')
}

const sendMessage = async () => {
  const message = inputMessage.value.trim()
  if (!message) return
  if (isLoading.value) return
  
  // 添加用户消息
  messages.value.push({
    content: message,
    isUser: true
  })
  
  inputMessage.value = ''
  isLoading.value = true
  
  // 添加空的AI消息占位
  const aiMessageIndex = messages.value.length
  messages.value.push({
    content: '',
    isUser: false
  })
  
  await nextTick()
  scrollToBottom()
  
  try {
    // 获取 token
    const token = localStorage.getItem('token')
    const userId = authStore.userInfo?.id || 1
    
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': token ? `Bearer ${token}` : ''
      },
      body: JSON.stringify({
        user_id: userId,
        message: message
      })
    })
    
    if (!response.ok) {
      throw new Error('请求失败')
    }
    
    // 处理流式响应
    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''
    
    while (true) {
      const { done, value } = await reader.read()
      if (done) break
      
      buffer += decoder.decode(value, { stream: true })
      
      // 处理 SSE 数据
      const lines = buffer.split('\n')
      buffer = lines.pop() || ''
      
      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const data = line.slice(6).trim()
          
          if (data === '[DONE]' || data === '') {
            continue
          }
          
          // 打字机效果：逐字显示，每个字延迟 30-80ms
          for (const char of data) {
            messages.value[aiMessageIndex].content += char
            await nextTick()
            scrollToBottom()
            // 空格和换行不延迟
            if (char !== ' ' && char !== '\n' && char !== '\r') {
              await new Promise(resolve => setTimeout(resolve, 30 + Math.random() * 50))
            }
          }
        }
      }
    }
    
  } catch (error) {
    console.error('Chat error:', error)
    messages.value[aiMessageIndex].content = '抱歉，发生了错误，请稍后重试。'
    ElMessage.error('AI 回复失败')
  } finally {
    isLoading.value = false
    await nextTick()
    scrollToBottom()
  }
}

const scrollToBottom = () => {
  if (messageList.value) {
    messageList.value.scrollTop = messageList.value.scrollHeight
  }
}
</script>

<style scoped>
.ai-container {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 100px);
  background-color: #f5f5f5;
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

.title {
  font-size: 18px;
  font-weight: bold;
}

.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 15px;
  padding-bottom: 80px;
}

.message-item {
  display: flex;
  margin-bottom: 20px;
}

.message-item.bot-message {
  justify-content: flex-start;
}

.message-item.user-message {
  justify-content: flex-end;
}

.message-content {
  max-width: 70%;
  padding: 12px 16px;
  border-radius: 18px;
  font-size: 14px;
  line-height: 1.6;
  white-space: pre-wrap;
}

.bot-message .message-content {
  background-color: #ffffff;
  border-radius: 0 18px 18px 18px;
  color: #333;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.user-message .message-content {
  background-color: #4a90d9;
  border-radius: 18px 0 18px 18px;
  color: white;
}

.message-content.loading {
  display: flex;
  gap: 8px;
  padding: 16px;
}

.dot {
  width: 8px;
  height: 8px;
  background-color: #999;
  border-radius: 50%;
  animation: loading 1s infinite ease-in-out;
}

.dot:nth-child(2) {
  animation-delay: 0.2s;
}

.dot:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes loading {
  0%, 80%, 100% {
    transform: scale(0);
    opacity: 0.5;
  }
  40% {
    transform: scale(1);
    opacity: 1;
  }
}

.input-area {
  position: fixed;
  bottom: 60px;
  left: 0;
  right: 0;
  display: flex;
  padding: 10px 15px;
  background-color: #ffffff;
  border-top: 1px solid #eee;
  gap: 10px;
  z-index: 10;
}

.input-box {
  flex: 1;
  height: 40px;
  padding: 0 15px;
  border: 1px solid #ddd;
  border-radius: 20px;
  font-size: 14px;
  outline: none;
}

.input-box:focus {
  border-color: #3ccc7a;
}

.input-box:disabled {
  background-color: #f5f5f5;
  cursor: not-allowed;
}

.send-btn {
  width: 60px;
  height: 40px;
  background-color: #3ccc7a;
  color: white;
  border: none;
  border-radius: 20px;
  font-size: 14px;
  cursor: pointer;
}

.send-btn:hover:not(:disabled) {
  background-color: #2eaf6a;
}

.send-btn:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.send-btn .typing-indicator {
  display: inline-flex;
  gap: 3px;
}

.send-btn .typing-indicator span {
  width: 5px;
  height: 5px;
  background-color: white;
  border-radius: 50%;
  animation: typing 1s infinite ease-in-out;
}

.send-btn .typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.send-btn .typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%, 80%, 100% {
    transform: scale(0.8);
    opacity: 0.5;
  }
  40% {
    transform: scale(1);
    opacity: 1;
  }
}
</style>

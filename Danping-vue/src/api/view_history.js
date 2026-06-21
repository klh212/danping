import request from '@/utils/request'

/**
 * 添加浏览记录
 * @param {number} newsId - 新闻ID
 * @returns {Promise}
 */
export const addViewHistory = (newsId) => {
  return request({
    url: '/view_history/add',
    method: 'post',
    data: {
      newsId
    },
  })
}

/**
 * 获取浏览历史列表
 * @param {number} page - 页码，默认为1
 * @param {number} pageSize - 每页条数，默认为10
 * @returns {Promise}
 */
export const getViewHistoryList = (page = 1, pageSize = 10) => {
  return request({
    url: '/view_history/list',
    method: 'get',
    params: {
      page,
      pageSize
    },
  })
}

/**
 * 删除单条浏览记录
 * @param {number} newsId - 新闻ID
 * @returns {Promise}
 */
export const removeViewHistory = (newsId) => {
  return request({
    url: '/view_history/remove',
    method: 'delete',
    params: {
      newsId
    },
  })
}

/**
 * 清空所有浏览记录
 * @returns {Promise}
 */
export const clearAllViewHistory = () => {
  return request({
    url: '/view_history/clear',
    method: 'delete',
  })
}

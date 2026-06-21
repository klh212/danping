import request from '@/utils/request'

export const checkFavorite = (newsId) => {
  return request({
    url: '/favorite/check',
    method: 'get',
    params: {
      id: newsId
    },
  })
}

export const addFavorite = (newsId) => {
  return request({
    url: '/favorite/add',
    method: 'post',
    data: {
      newsId: newsId
    },
  })
}

export const removeFavorite = (newsId) => {
  return request({
    url: '/favorite/remove',
    method: 'delete',
    params: {
      newsId: newsId
    },
  })
}

export const getFavoriteList = (page = 1, pageSize = 10) => {
  return request({
    url: '/favorite/list',
    method: 'get',
    params: {
      page,
      pageSize
    },
  })
}

export const clearAllFavorites = () => {
  return request({
    url: '/favorite/clear',
    method: 'delete',
  })
}
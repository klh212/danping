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
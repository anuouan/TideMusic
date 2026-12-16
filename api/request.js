// API 请求核心
// 所有业务 api 模块都通过这里发请求，页面不直接调 uni.request
import config from '@/config'

const BASE_URL = config.baseApi
const TIMEOUT = config.requestTimeout || 15000

// NetEase API 用 cookie 维持登录态
const getCookie = () => uni.getStorageSync('ncmCookie') || ''

const request = (url, method = 'GET', data = {}, options = {}) => {
  const { cache = false, headers = {} } = options

  const cacheKey = `ncm:${method}:${url}:${JSON.stringify(data)}`
  if (cache) {
    const cached = uni.getStorageSync(cacheKey)
    if (cached) return Promise.resolve(cached)
  }

  return new Promise((resolve, reject) => {
    uni.request({
      url: BASE_URL + url,
      method,
      data,
      timeout: TIMEOUT,
      header: {
        'Content-Type': 'application/json',
        cookie: getCookie(),
        ...headers
      },
      success: (res) => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          const body = res.data
          // NetEase API 成功码为 200
          if (body && body.code !== undefined && body.code !== 200) {
            uni.showToast({ title: body.msg || `错误码 ${body.code}`, icon: 'none' })
            return reject(body)
          }
          if (cache) uni.setStorageSync(cacheKey, body)
          return resolve(body)
        }
        uni.showToast({ title: `请求失败 ${res.statusCode}`, icon: 'none' })
        reject(res)
      },
      fail: (err) => {
        uni.showToast({ title: '网络错误，请检查音乐源服务', icon: 'none' })
        reject(err)
      }
    })
  })
}

export const get = (url, params = {}, options = {}) => request(url, 'GET', params, options)
export const post = (url, data = {}, options = {}) => request(url, 'POST', data, options)

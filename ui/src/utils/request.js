import axios from 'axios'
import { ElMessage } from 'element-plus'

const request = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

request.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = 'Bearer ' + token
  }
  return config
})

function extractMessage(data) {
  if (!data) return ''
  if (typeof data === 'string') return data
  if (data.detail) return typeof data.detail === 'string' ? data.detail : ''
  if (data.message) return data.message
  if (data.non_field_errors) return Array.isArray(data.non_field_errors) ? data.non_field_errors[0] : data.non_field_errors
  for (const key of Object.keys(data)) {
    const val = data[key]
    if (Array.isArray(val) && val.length > 0) return val[0]
    if (typeof val === 'string') return val
  }
  return ''
}

request.interceptors.response.use(
  (response) => response.data,
  (error) => {
    const status = error.response?.status
    const data = error.response?.data
    let message = extractMessage(data)
    if (!message) {
      if (status === 400) message = '输入信息有误，请检查后重试'
      else if (status === 401) {
        message = '登录已过期，请重新登录'
        localStorage.removeItem('token')
        localStorage.removeItem('refresh')
        if (window.location.pathname !== '/login') {
          window.location.href = '/login?redirect=' + encodeURIComponent(window.location.pathname)
        }
      }
      else if (status === 403) message = '没有权限执行此操作'
      else if (status === 404) message = '请求的资源不存在'
      else if (status === 500) message = '服务器错误，请稍后重试'
      else message = '请求失败，请稍后重试'
    }
    ElMessage.error(message)
    error.displayMessage = message
    return Promise.reject(error)
  }
)

export default request
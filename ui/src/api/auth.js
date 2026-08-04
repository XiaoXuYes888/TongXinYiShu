import request from '@/utils/request'

export function register(data) {
  return request.post('/auth/register/', data)
}

export function login(data) {
  return request.post('/auth/login/', data)
}

export function getUserInfo() {
  return request.get('/auth/userinfo/')
}

export function updateProfile(data) {
  return request.put('/auth/profile/update/', data)
}

export function changePassword(data) {
  return request.post('/auth/change-password/', data)
}
export function submitFeedback(data) {
  return request.post('/auth/feedback/', data)
}
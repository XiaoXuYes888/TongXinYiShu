import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login as loginApi, register as registerApi, getUserInfo } from '@/api/auth'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(null)

  const isLoggedIn = computed(() => !!token.value)

  async function login(form) {
    const res = await loginApi(form)
    token.value = res.token.access
    userInfo.value = res.user
    localStorage.setItem('token', res.token.access)
    localStorage.setItem('refresh', res.token.refresh)
    // Auto-fetch full user info including profile/VIP status
    try { await fetchUserInfo() } catch {}
    return res
  }

  async function register(form) {
    const res = await registerApi(form)
    token.value = res.token.access
    userInfo.value = res.user
    localStorage.setItem('token', res.token.access)
    localStorage.setItem('refresh', res.token.refresh)
    return res
  }

  async function fetchUserInfo() {
    if (!token.value) return
    try {
      const res = await getUserInfo()
      userInfo.value = res
    } catch {
      logout()
    }
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('refresh')
  }

  return { token, userInfo, isLoggedIn, login, register, fetchUserInfo, logout }
})
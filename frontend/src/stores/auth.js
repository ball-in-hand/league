import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { api } from '../api/client'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const loading = ref(false)

  const isAuthenticated = computed(() => !!user.value)
  const role = computed(() => user.value?.role || 'default')
  const isAdmin = computed(() => role.value === 'admin')
  const isLO = computed(() => ['admin', 'lo'].includes(role.value))
  const isDR = computed(() => ['admin', 'lo', 'dr'].includes(role.value))

  async function fetchUser() {
    try {
      loading.value = true
      const data = await api.get('/users/me')
      user.value = data
    } catch {
      user.value = null
    } finally {
      loading.value = false
    }
  }

  function loginWith(provider) {
    window.location.href = `/api/v1/auth/login/${provider}`
  }

  async function logout() {
    await api.post('/auth/logout')
    user.value = null
    window.location.href = '/'
  }

  // Try to fetch user on store init (check if already logged in via cookie)
  fetchUser()

  return { user, loading, isAuthenticated, role, isAdmin, isLO, isDR, fetchUser, loginWith, logout }
})

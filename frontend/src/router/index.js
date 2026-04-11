import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  // Public routes
  {
    path: '/',
    name: 'landing',
    component: () => import('../views/LandingPage.vue'),
    meta: { public: true },
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('../views/LoginPage.vue'),
    meta: { public: true },
  },
  {
    path: '/league-finder',
    name: 'league-finder',
    component: () => import('../views/LeagueFinder.vue'),
    meta: { public: true },
  },
  {
    path: '/schedule/:divisionId',
    name: 'public-schedule',
    component: () => import('../views/PublicSchedule.vue'),
    meta: { public: true },
  },

  // Authenticated routes
  {
    path: '/dashboard',
    name: 'dashboard',
    component: () => import('../views/Dashboard.vue'),
  },

  // App modules (lazy loaded)
  {
    path: '/schedules',
    name: 'schedules',
    component: () => import('../views/apps/ScheduleApp.vue'),
  },
  {
    path: '/scorekeeping',
    name: 'scorekeeping',
    component: () => import('../views/apps/ScorekeeperApp.vue'),
  },
  {
    path: '/stats',
    name: 'stats',
    component: () => import('../views/apps/StatsApp.vue'),
  },
  {
    path: '/messages',
    name: 'messages',
    component: () => import('../views/apps/MessagesApp.vue'),
  },

  // Admin/LO routes
  {
    path: '/admin/leagues',
    name: 'manage-leagues',
    component: () => import('../views/admin/ManageLeagues.vue'),
    meta: { roles: ['admin', 'lo'] },
  },
  {
    path: '/admin/divisions',
    name: 'manage-divisions',
    component: () => import('../views/admin/ManageDivisions.vue'),
    meta: { roles: ['admin', 'lo'] },
  },
  {
    path: '/admin/users',
    name: 'manage-users',
    component: () => import('../views/admin/ManageUsers.vue'),
    meta: { roles: ['admin'] },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to) => {
  const authStore = useAuthStore()

  if (to.meta.public) return true

  if (!authStore.isAuthenticated) {
    return { name: 'login', query: { redirect: to.fullPath } }
  }

  if (to.meta.roles && !to.meta.roles.includes(authStore.user?.role)) {
    return { name: 'dashboard' }
  }

  return true
})

export default router

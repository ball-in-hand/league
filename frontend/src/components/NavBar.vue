<template>
  <nav class="navbar">
    <div class="container navbar-inner">
      <router-link to="/dashboard" class="navbar-brand">
        <span class="brand-icon">&#9899;</span>
        ball-in-hand
      </router-link>

      <div class="navbar-links">
        <router-link to="/dashboard">Dashboard</router-link>
        <router-link to="/schedules">Schedules</router-link>
        <router-link to="/scorekeeping">Scorekeeping</router-link>
        <router-link to="/stats">Stats</router-link>
        <router-link to="/messages">Messages</router-link>
        <router-link v-if="authStore.isLO" to="/admin/leagues">Manage</router-link>
      </div>

      <div class="navbar-user">
        <span class="user-name">{{ authStore.user?.name }}</span>
        <span class="badge">{{ authStore.role }}</span>
        <button class="btn btn-outline" @click="authStore.logout">Logout</button>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useAuthStore } from '../stores/auth'
const authStore = useAuthStore()
</script>

<style scoped>
.navbar {
  background: var(--color-bg);
  border-bottom: 1px solid var(--color-border);
  padding: 0.75rem 0;
  position: sticky;
  top: 0;
  z-index: 100;
}

.navbar-inner {
  display: flex;
  align-items: center;
  gap: 2rem;
}

.navbar-brand {
  font-size: 1.125rem;
  font-weight: 700;
  color: var(--color-primary);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.brand-icon {
  font-size: 1.25rem;
}

.navbar-links {
  display: flex;
  gap: 1.25rem;
  flex: 1;
}

.navbar-links a {
  color: var(--color-text-secondary);
  font-size: 0.875rem;
  font-weight: 500;
  padding: 0.25rem 0;
  border-bottom: 2px solid transparent;
  transition: all var(--transition);
}

.navbar-links a:hover,
.navbar-links a.router-link-active {
  color: var(--color-primary);
  border-bottom-color: var(--color-primary);
}

.navbar-user {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.user-name {
  font-size: 0.875rem;
  font-weight: 500;
}
</style>

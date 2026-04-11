<template>
  <div class="dashboard">
    <div class="container">
      <header class="dash-header">
        <div>
          <h1>Dashboard</h1>
          <p class="dash-sub">Welcome back, {{ authStore.user?.name }}</p>
        </div>
      </header>

      <!-- App Grid -->
      <section class="app-grid">
        <router-link to="/schedules" class="card app-card">
          <div class="app-icon">&#128197;</div>
          <div class="app-info">
            <h3>Schedules</h3>
            <p>View and manage match schedules and table assignments</p>
          </div>
          <span class="app-arrow">&rarr;</span>
        </router-link>

        <router-link to="/scorekeeping" class="card app-card">
          <div class="app-icon">&#127919;</div>
          <div class="app-info">
            <h3>Scorekeeping</h3>
            <p>Record live scores on match night</p>
          </div>
          <span class="badge">Coming Soon</span>
        </router-link>

        <router-link to="/stats" class="card app-card">
          <div class="app-icon">&#128200;</div>
          <div class="app-info">
            <h3>Stats & History</h3>
            <p>Player stats, match history, and performance trends</p>
          </div>
          <span class="badge">Coming Soon</span>
        </router-link>

        <router-link to="/messages" class="card app-card">
          <div class="app-icon">&#128172;</div>
          <div class="app-info">
            <h3>Messages</h3>
            <p>Team and division communication</p>
          </div>
          <span class="badge">Coming Soon</span>
        </router-link>
      </section>

      <!-- Admin Section -->
      <section v-if="authStore.isLO" class="admin-section">
        <h2>League Management</h2>
        <div class="admin-grid">
          <router-link to="/admin/leagues" class="card admin-card">
            <h3>Leagues</h3>
            <p>Create and manage leagues</p>
          </router-link>
          <router-link to="/admin/divisions" class="card admin-card">
            <h3>Divisions</h3>
            <p>Manage divisions, venues, and sessions</p>
          </router-link>
          <router-link v-if="authStore.isAdmin" to="/admin/users" class="card admin-card">
            <h3>Users</h3>
            <p>Manage user accounts and roles</p>
          </router-link>
        </div>
      </section>

      <!-- Quick Info for Default Users -->
      <section v-if="!authStore.isLO" class="user-section">
        <h2>Your Leagues</h2>
        <p class="placeholder-text">Your division schedules and upcoming matches will appear here.</p>
      </section>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from '../stores/auth'
const authStore = useAuthStore()
</script>

<style scoped>
.dashboard {
  padding: 2rem 0;
}

.dash-header {
  margin-bottom: 2rem;
}

.dash-header h1 {
  font-size: 1.75rem;
  font-weight: 700;
}

.dash-sub {
  color: var(--color-text-secondary);
}

.app-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1rem;
  margin-bottom: 3rem;
}

.app-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  text-decoration: none;
  color: var(--color-text);
  cursor: pointer;
}

.app-card:hover {
  border-color: var(--color-primary);
}

.app-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.app-info {
  flex: 1;
}

.app-info h3 {
  font-size: 1rem;
  font-weight: 600;
  margin-bottom: 0.25rem;
}

.app-info p {
  font-size: 0.8125rem;
  color: var(--color-text-secondary);
}

.app-arrow {
  color: var(--color-primary);
  font-size: 1.25rem;
}

.admin-section,
.user-section {
  margin-top: 2rem;
}

.admin-section h2,
.user-section h2 {
  font-size: 1.25rem;
  font-weight: 600;
  margin-bottom: 1rem;
}

.admin-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.admin-card {
  text-decoration: none;
  color: var(--color-text);
  cursor: pointer;
  border-left: 3px solid var(--color-primary);
}

.admin-card:hover {
  border-color: var(--color-primary);
}

.admin-card h3 {
  font-size: 0.9375rem;
  font-weight: 600;
  margin-bottom: 0.25rem;
}

.admin-card p {
  font-size: 0.8125rem;
  color: var(--color-text-secondary);
}

.placeholder-text {
  color: var(--color-text-secondary);
  font-size: 0.875rem;
  padding: 2rem;
  text-align: center;
  background: var(--gray-50);
  border-radius: var(--radius-lg);
}
</style>

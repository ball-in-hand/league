<template>
  <div class="admin-page">
    <div class="container">
      <header class="page-header">
        <h1>Manage Users</h1>
        <p class="page-desc">View user accounts and manage role assignments.</p>
      </header>

      <!-- Search & Filter Bar -->
      <div class="toolbar">
        <input
          v-model="searchQuery"
          type="text"
          class="input search-input"
          placeholder="Search by name or email..."
          @input="debouncedSearch"
        />
        <select v-model="roleFilter" class="input role-select" @change="loadUsers">
          <option value="">All Roles</option>
          <option value="admin">Admin</option>
          <option value="lo">League Operator</option>
          <option value="dr">Division Rep</option>
          <option value="default">Default</option>
        </select>
        <select v-model.number="pageSize" class="input page-size-select" @change="onPageSizeChange">
          <option :value="20">20 / page</option>
          <option :value="50">50 / page</option>
          <option :value="100">100 / page</option>
        </select>
      </div>

      <!-- Users Table -->
      <div v-if="loading" class="loading">Loading users...</div>

      <div v-else-if="users.length === 0" class="empty">
        <p>No users found.</p>
      </div>

      <div v-else class="table-wrapper">
        <table class="user-table">
          <thead>
            <tr>
              <th>User</th>
              <th>Email</th>
              <th>Role</th>
              <th>Joined</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in users" :key="user.id" :class="{ 'row-disabled': !user.is_active }">
              <td class="user-cell">
                <img
                  v-if="user.avatar_url"
                  :src="user.avatar_url"
                  class="avatar"
                  alt=""
                />
                <div v-else class="avatar avatar-placeholder">
                  {{ user.name.charAt(0).toUpperCase() }}
                </div>
                <span class="user-name">{{ user.name }}</span>
              </td>
              <td class="email-cell">{{ user.email }}</td>
              <td>
                <span :class="['badge', `badge-${user.role}`]">
                  {{ roleLabel(user.role) }}
                </span>
              </td>
              <td class="date-cell">{{ formatDate(user.created_at) }}</td>
              <td>
                <button
                  class="btn btn-status"
                  :class="user.is_active ? 'btn-active' : 'btn-disabled-user'"
                  :disabled="user.id === authStore.user?.id"
                  @click="toggleActive(user)"
                >
                  {{ user.is_active ? 'Active' : 'Disabled' }}
                </button>
              </td>
              <td>
                <select
                  :value="user.role"
                  class="input role-change"
                  :disabled="user.id === authStore.user?.id"
                  @change="changeRole(user, $event.target.value)"
                >
                  <option value="admin">Admin</option>
                  <option value="lo">League Operator</option>
                  <option value="dr">Division Rep</option>
                  <option value="default">Default</option>
                </select>
              </td>
            </tr>
          </tbody>
        </table>

        <!-- Pagination -->
        <div class="pagination" v-if="totalPages > 1">
          <button
            class="btn btn-outline"
            :disabled="page === 1"
            @click="goToPage(page - 1)"
          >
            &larr; Prev
          </button>
          <span class="page-info">
            Page {{ page }} of {{ totalPages }} ({{ total }} users)
          </span>
          <button
            class="btn btn-outline"
            :disabled="page >= totalPages"
            @click="goToPage(page + 1)"
          >
            Next &rarr;
          </button>
        </div>
      </div>

      <!-- Role Change Confirmation -->
      <div v-if="pendingChange" class="modal-overlay" @click.self="pendingChange = null">
        <div class="modal card">
          <h3>Change Role</h3>
          <p>
            Change <strong>{{ pendingChange.user.name }}</strong> from
            <span :class="['badge', `badge-${pendingChange.user.role}`]">{{ roleLabel(pendingChange.user.role) }}</span>
            to
            <span :class="['badge', `badge-${pendingChange.newRole}`]">{{ roleLabel(pendingChange.newRole) }}</span>?
          </p>
          <div class="modal-actions">
            <button class="btn btn-outline" @click="pendingChange = null">Cancel</button>
            <button class="btn btn-primary" @click="confirmRoleChange">Confirm</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { api } from '../../api/client'
import { useAuthStore } from '../../stores/auth'

const authStore = useAuthStore()

const users = ref([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const loading = ref(true)
const searchQuery = ref('')
const roleFilter = ref('')
const pendingChange = ref(null)

let searchTimeout = null

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

const roleLabels = {
  admin: 'Admin',
  lo: 'League Operator',
  dr: 'Division Rep',
  default: 'Default',
}

function roleLabel(role) {
  return roleLabels[role] || role
}

function formatDate(dateStr) {
  if (!dateStr) return '—'
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
  })
}

async function loadUsers() {
  loading.value = true
  try {
    const params = new URLSearchParams()
    params.set('page', page.value)
    params.set('page_size', pageSize.value)
    if (searchQuery.value) params.set('q', searchQuery.value)
    if (roleFilter.value) params.set('role', roleFilter.value)

    const data = await api.get(`/users/?${params}`)
    users.value = data.users
    total.value = data.total
  } catch (err) {
    console.error('Failed to load users:', err)
  } finally {
    loading.value = false
  }
}

function debouncedSearch() {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    page.value = 1
    loadUsers()
  }, 300)
}

function goToPage(p) {
  page.value = p
  loadUsers()
}

function onPageSizeChange() {
  page.value = 1
  loadUsers()
}

async function toggleActive(user) {
  if (user.id === authStore.user?.id) return
  try {
    await api.patch(`/users/${user.id}/active`, { is_active: !user.is_active })
    user.is_active = !user.is_active
  } catch (err) {
    alert(`Failed to update status: ${err.message}`)
  }
}

function changeRole(user, newRole) {
  if (newRole === user.role) return
  pendingChange.value = { user, newRole }
}

async function confirmRoleChange() {
  const { user, newRole } = pendingChange.value
  try {
    await api.patch(`/users/${user.id}/role`, { role: newRole })
    user.role = newRole
  } catch (err) {
    alert(`Failed to change role: ${err.message}`)
  } finally {
    pendingChange.value = null
  }
}

onMounted(loadUsers)
</script>

<style scoped>
.admin-page {
  padding: 2rem 0;
}

.page-header {
  margin-bottom: 1.5rem;
}

.page-header h1 {
  font-size: 1.75rem;
  font-weight: 700;
  margin-bottom: 0.25rem;
}

.page-desc {
  color: var(--color-text-secondary);
}

.toolbar {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.search-input {
  flex: 1;
  max-width: 400px;
}

.role-select {
  width: 180px;
}

.page-size-select {
  width: 120px;
}

.table-wrapper {
  overflow-x: auto;
}

.user-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.875rem;
}

.user-table th {
  text-align: left;
  padding: 0.75rem;
  border-bottom: 2px solid var(--color-border);
  color: var(--color-text-secondary);
  font-weight: 500;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.user-table td {
  padding: 0.75rem;
  border-bottom: 1px solid var(--color-border);
  vertical-align: middle;
}

.user-table tr:hover {
  background: var(--gray-50);
}

.user-cell {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  flex-shrink: 0;
}

.avatar-placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--blue-100);
  color: var(--blue-700);
  font-weight: 600;
  font-size: 0.875rem;
}

.user-name {
  font-weight: 500;
}

.email-cell {
  color: var(--color-text-secondary);
}

.date-cell {
  color: var(--color-text-secondary);
  white-space: nowrap;
}

.role-change {
  width: 160px;
  padding: 0.25rem 0.5rem;
  font-size: 0.8125rem;
}

.badge-admin {
  background: var(--blue-100);
  color: var(--blue-800);
}

.badge-lo {
  background: #dcfce7;
  color: #166534;
}

.badge-dr {
  background: #fef3c7;
  color: #92400e;
}

.badge-default {
  background: var(--gray-100);
  color: var(--gray-600);
}

.row-disabled {
  opacity: 0.5;
}

.btn-status {
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 500;
  border-radius: 9999px;
  border: none;
  cursor: pointer;
}

.btn-active {
  background: #dcfce7;
  color: #166534;
}

.btn-disabled-user {
  background: #fee2e2;
  color: #991b1b;
}

.pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid var(--color-border);
}

.page-info {
  font-size: 0.875rem;
  color: var(--color-text-secondary);
}

.loading,
.empty {
  text-align: center;
  padding: 3rem;
  color: var(--color-text-secondary);
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
}

.modal {
  width: 100%;
  max-width: 420px;
}

.modal h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin-bottom: 0.75rem;
}

.modal p {
  font-size: 0.875rem;
  margin-bottom: 1.25rem;
  line-height: 1.6;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.75rem;
}

@media (max-width: 768px) {
  .toolbar {
    flex-direction: column;
  }

  .search-input,
  .role-select {
    max-width: 100%;
    width: 100%;
  }
}
</style>

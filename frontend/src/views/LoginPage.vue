<template>
  <div class="login-page">
    <div class="login-card card">
      <h1>Sign in to ball-in-hand</h1>
      <p class="login-sub">Choose your preferred login method</p>

      <div class="login-providers">
        <button class="btn btn-provider" @click="authStore.loginWith('google')">
          <span class="provider-icon">G</span>
          Continue with Google
        </button>
        <button class="btn btn-provider" @click="authStore.loginWith('facebook')">
          <span class="provider-icon">f</span>
          Continue with Facebook
        </button>
        <button class="btn btn-provider" @click="authStore.loginWith('github')">
          <span class="provider-icon">&lt;/&gt;</span>
          Continue with GitHub
        </button>
        <button class="btn btn-provider" @click="authStore.loginWith('apple')">
          <span class="provider-icon">&#63743;</span>
          Continue with Apple
        </button>

        <div class="divider">
          <span>or</span>
        </div>

        <button class="btn btn-provider" @click="authStore.loginWith('auth0')">
          <span class="provider-icon">&#9993;</span>
          Continue with Email
        </button>
      </div>

      <p class="login-footer">
        <router-link to="/">Back to home</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from '../stores/auth'
const authStore = useAuthStore()
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--blue-50);
  padding: 2rem;
}

.login-card {
  width: 100%;
  max-width: 400px;
  text-align: center;
}

.login-card h1 {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 0.25rem;
}

.login-sub {
  color: var(--color-text-secondary);
  font-size: 0.875rem;
  margin-bottom: 1.5rem;
}

.login-providers {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.btn-provider {
  width: 100%;
  padding: 0.625rem 1rem;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  transition: all var(--transition);
}

.btn-provider:hover {
  background: var(--gray-50);
  border-color: var(--color-primary);
}

.provider-icon {
  width: 1.5rem;
  text-align: center;
  font-weight: 700;
  color: var(--color-primary);
}

.divider {
  display: flex;
  align-items: center;
  gap: 1rem;
  color: var(--color-text-secondary);
  font-size: 0.75rem;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--color-border);
}

.login-footer {
  margin-top: 1.5rem;
  font-size: 0.875rem;
}
</style>

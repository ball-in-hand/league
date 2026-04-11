<template>
  <div class="finder-page">
    <div class="container">
      <header class="finder-header">
        <h1>Find a League</h1>
        <p>Search for billiards leagues and divisions near you</p>
      </header>

      <div class="search-bar">
        <input
          v-model="query"
          type="text"
          class="input search-input"
          placeholder="Search by league name, venue, or city..."
        />
        <button class="btn btn-primary" @click="search">Search</button>
      </div>

      <div v-if="results.length" class="results">
        <div v-for="league in results" :key="league.id" class="card result-card">
          <h3>{{ league.name }}</h3>
          <div class="result-divisions">
            <div v-for="div in league.divisions" :key="div.id" class="result-division">
              <span class="badge">{{ div.format }}</span>
              <span>{{ div.name }}</span>
              <router-link :to="`/schedule/${div.id}`" class="btn btn-outline">View Schedule</router-link>
            </div>
          </div>
        </div>
      </div>

      <div v-else class="no-results">
        <p>Search for a league to view schedules and standings.</p>
      </div>

      <p class="finder-footer">
        <router-link to="/">&larr; Back to home</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const query = ref('')
const results = ref([])

async function search() {
  // TODO: Wire to /api/v1/public/leagues?q=query
  results.value = []
}
</script>

<style scoped>
.finder-page {
  padding: 3rem 0;
}

.finder-header {
  text-align: center;
  margin-bottom: 2rem;
}

.finder-header h1 {
  font-size: 2rem;
  font-weight: 700;
}

.finder-header p {
  color: var(--color-text-secondary);
}

.search-bar {
  display: flex;
  gap: 0.75rem;
  max-width: 600px;
  margin: 0 auto 2rem;
}

.search-input {
  flex: 1;
}

.results {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-width: 800px;
  margin: 0 auto;
}

.result-card h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin-bottom: 0.75rem;
}

.result-division {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.5rem 0;
  border-top: 1px solid var(--color-border);
}

.no-results {
  text-align: center;
  padding: 3rem;
  color: var(--color-text-secondary);
}

.finder-footer {
  text-align: center;
  margin-top: 2rem;
}
</style>

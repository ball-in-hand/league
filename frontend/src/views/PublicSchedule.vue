<template>
  <div class="schedule-page">
    <div class="container">
      <header class="schedule-header">
        <router-link to="/league-finder">&larr; Back to League Finder</router-link>
        <h1>{{ schedule?.session_name || 'Division Schedule' }}</h1>
      </header>

      <div v-if="loading" class="loading">Loading schedule...</div>

      <div v-else-if="schedule" class="schedule-weeks">
        <div v-for="week in groupedByWeek" :key="week.number" class="card week-card">
          <h3>Week {{ week.number }} — {{ formatDate(week.matches[0]?.date) }}</h3>
          <table class="match-table">
            <thead>
              <tr>
                <th>Home</th>
                <th>Away</th>
                <th>Table</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="match in week.matches" :key="`${match.home_team_id}-${match.away_team_id}`">
                <td>Team {{ match.home_team_id }}</td>
                <td>Team {{ match.away_team_id }}</td>
                <td>{{ match.table_id || '—' }}</td>
                <td><span class="badge">{{ match.status }}</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <div v-else class="no-schedule">
        <p>No active schedule found for this division.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const schedule = ref(null)
const loading = ref(true)

const groupedByWeek = computed(() => {
  if (!schedule.value?.matches) return []
  const weeks = {}
  for (const m of schedule.value.matches) {
    if (!weeks[m.week_number]) weeks[m.week_number] = { number: m.week_number, matches: [] }
    weeks[m.week_number].matches.push(m)
  }
  return Object.values(weeks).sort((a, b) => a.number - b.number)
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
}

onMounted(async () => {
  try {
    const res = await fetch(`/api/v1/public/divisions/${route.params.divisionId}/schedule`)
    if (res.ok) {
      schedule.value = await res.json()
    }
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.schedule-page {
  padding: 2rem 0;
}

.schedule-header {
  margin-bottom: 2rem;
}

.schedule-header a {
  font-size: 0.875rem;
  display: block;
  margin-bottom: 0.5rem;
}

.schedule-header h1 {
  font-size: 1.75rem;
  font-weight: 700;
}

.schedule-weeks {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.week-card h3 {
  font-size: 1rem;
  font-weight: 600;
  margin-bottom: 0.75rem;
  color: var(--color-primary);
}

.match-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.875rem;
}

.match-table th {
  text-align: left;
  padding: 0.5rem;
  border-bottom: 2px solid var(--color-border);
  color: var(--color-text-secondary);
  font-weight: 500;
  font-size: 0.75rem;
  text-transform: uppercase;
}

.match-table td {
  padding: 0.5rem;
  border-bottom: 1px solid var(--color-border);
}

.loading,
.no-schedule {
  text-align: center;
  padding: 3rem;
  color: var(--color-text-secondary);
}
</style>

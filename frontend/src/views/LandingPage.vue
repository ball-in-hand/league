<template>
  <div class="landing">
    <!-- Hero -->
    <section class="hero">
      <div class="container hero-inner">
        <h1>Manage your pool league.<br />All in one place.</h1>
        <p class="hero-sub">
          Scheduling, scorekeeping, stats, and communication — built for league operators and players.
        </p>
        <div class="hero-actions">
          <router-link to="/league-finder" class="btn btn-primary btn-lg">Find a League</router-link>
          <router-link to="/login" class="btn btn-outline btn-lg">Sign In</router-link>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="features">
      <div class="container">
        <h2 class="section-title">Everything your league needs</h2>
        <div class="feature-grid">
          <div class="card feature-card">
            <div class="feature-icon">&#128197;</div>
            <h3>Schedule Management</h3>
            <p>Generate fair schedules with automatic table assignments. Handle bye weeks, uneven teams, and multi-venue divisions.</p>
          </div>
          <div class="card feature-card">
            <div class="feature-icon">&#127919;</div>
            <h3>Live Scorekeeping</h3>
            <p>Record scores in real-time on match night. Players and fans can follow along from anywhere.</p>
            <span class="badge">Coming Soon</span>
          </div>
          <div class="card feature-card">
            <div class="feature-icon">&#128200;</div>
            <h3>Player Stats & History</h3>
            <p>Track win rates, match history, and player performance across sessions and seasons.</p>
            <span class="badge">Coming Soon</span>
          </div>
          <div class="card feature-card">
            <div class="feature-icon">&#128269;</div>
            <h3>League Finder</h3>
            <p>Find leagues and divisions near you. View schedules, standings, and venues — no account needed.</p>
          </div>
          <div class="card feature-card">
            <div class="feature-icon">&#128172;</div>
            <h3>Messaging</h3>
            <p>Team and division communication built in. Announce schedule changes, coordinate lineups, talk trash.</p>
            <span class="badge">Coming Soon</span>
          </div>
          <div class="card feature-card">
            <div class="feature-icon">&#128274;</div>
            <h3>Role-Based Access</h3>
            <p>Admins, league operators, division reps, and players — everyone sees what they need, nothing they don't.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta">
      <div class="container cta-inner">
        <h2>Ready to run your league smarter?</h2>
        <p>Get started for free. No credit card required.</p>
        <router-link to="/login" class="btn btn-primary btn-lg">Get Started</router-link>
      </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
      <div class="container footer-inner">
        <span class="footer-brand">ball-in-hand.com</span>
        <span class="footer-copy">&copy; {{ new Date().getFullYear() }}</span>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.hero {
  padding: 6rem 0 4rem;
  text-align: center;
  background: linear-gradient(180deg, var(--blue-50) 0%, var(--color-bg) 100%);
}

.hero h1 {
  font-size: 3rem;
  font-weight: 800;
  line-height: 1.15;
  color: var(--gray-900);
  margin-bottom: 1rem;
}

.hero-sub {
  font-size: 1.25rem;
  color: var(--color-text-secondary);
  max-width: 600px;
  margin: 0 auto 2rem;
}

.hero-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

.features {
  padding: 4rem 0;
}

.section-title {
  text-align: center;
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 2.5rem;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.feature-card {
  text-align: center;
}

.feature-card h3 {
  font-size: 1.125rem;
  margin-bottom: 0.5rem;
}

.feature-card p {
  font-size: 0.875rem;
  color: var(--color-text-secondary);
  margin-bottom: 0.5rem;
}

.feature-icon {
  font-size: 2rem;
  margin-bottom: 0.75rem;
}

.cta {
  padding: 4rem 0;
  background: var(--blue-50);
}

.cta-inner {
  text-align: center;
}

.cta h2 {
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
}

.cta p {
  color: var(--color-text-secondary);
  margin-bottom: 1.5rem;
}

.footer {
  padding: 2rem 0;
  border-top: 1px solid var(--color-border);
}

.footer-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.footer-brand {
  font-weight: 600;
  color: var(--color-primary);
}

.footer-copy {
  color: var(--color-text-secondary);
  font-size: 0.875rem;
}

@media (max-width: 768px) {
  .hero h1 {
    font-size: 2rem;
  }

  .hero-actions {
    flex-direction: column;
    align-items: center;
  }
}
</style>

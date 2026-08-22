<template>
  <div class="admin-view">
    <header class="admin-header">
      <div class="header-content">
        <h1>📊 Admin Dashboard</h1>
        <p>Score Q&A pairs and view analytics</p>
      </div>
      <div class="nav-links">
        <a href="#/" class="back-link">← Back to Chat</a>
      </div>
    </header>

    <div class="admin-content">
      <AdminStats />
      <AdminQAScorer />
    </div>
  </div>
</template>

<script setup lang="ts">
import AdminStats from '../components/AdminStats.vue'
import AdminQAScorer from '../components/AdminQAScorer.vue'
</script>

<style scoped>
.admin-view {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: #f5f5f5;
}

.admin-header {
  background: linear-gradient(135deg, #1a202c 0%, #2d3748 100%);
  padding: 1.5rem;
  color: white;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.header-content h1 {
  margin: 0;
  font-size: 1.8rem;
}

.header-content p {
  margin: 0.5rem 0 0 0;
  opacity: 0.9;
  font-size: 0.95rem;
}

.nav-links {
  display: flex;
  gap: 1rem;
}

.back-link {
  color: white;
  text-decoration: none;
  padding: 0.5rem 1rem;
  border: 1px solid white;
  border-radius: 4px;
  transition: all 0.3s;
  font-size: 0.9rem;
}

.back-link:hover {
  background: white;
  color: #1a202c;
}

.admin-content {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

@media (max-width: 768px) {
  .admin-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }

  .header-content h1 {
    font-size: 1.5rem;
  }

  .nav-links {
    width: 100%;
  }

  .back-link {
    flex: 1;
    text-align: center;
  }

  .admin-content {
    padding: 1rem;
  }
}
</style>

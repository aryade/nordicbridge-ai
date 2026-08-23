<template>
  <div class="chat-view">
    <!-- Flow Progress -->
    <FlowProgress :current-step="'chat'" />

    <header class="chat-header">
      <div class="header-content">
        <h1>IndoFinn Chat</h1>
        <p>Ask any questions about relocating to Finland</p>
      </div>
      <div class="nav-links">
        <a href="#/learning" class="learning-link">📚 Learning System</a>
        <a href="#/admin" class="admin-link">Admin Dashboard</a>
      </div>
    </header>

    <ChatInterface />
  </div>
</template>

<script setup lang="ts">
import ChatInterface from '../components/ChatInterface.vue'
import FlowProgress from '../components/FlowProgress.vue'
</script>

<style scoped>
.chat-view {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.chat-header {
  background: rgba(0, 0, 0, 0.1);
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

.learning-link,
.admin-link {
  color: white;
  text-decoration: none;
  padding: 0.5rem 1rem;
  border: 1px solid white;
  border-radius: 4px;
  transition: all 0.3s;
  font-size: 0.9rem;
}

.learning-link:hover,
.admin-link:hover {
  background: white;
  color: #667eea;
}

@media (max-width: 768px) {
  .chat-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }

  .header-content h1 {
    font-size: 1.5rem;
  }

  .nav-links {
    width: 100%;
    flex-wrap: wrap;
  }

  .learning-link,
  .admin-link {
    flex: 1;
    text-align: center;
    min-width: 150px;
  }
}
</style>

<template>
  <div class="app-container">
    <Home v-if="currentView === 'home'" />
    <RoadmapView v-else-if="currentView === 'roadmap'" />
    <TaskDetailView v-else-if="currentView === 'task'" />
    <ChatView v-else-if="currentView === 'chat'" />
    <AdminView v-else-if="currentView === 'admin'" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import Home from './views/Home.vue'
import RoadmapView from './views/RoadmapView.vue'
import TaskDetailView from './views/TaskDetailView.vue'
import ChatView from './views/ChatView.vue'
import AdminView from './views/AdminView.vue'

const currentView = ref<'home' | 'roadmap' | 'task' | 'chat' | 'admin'>('home')

function determineView() {
  const hash = window.location.hash.slice(1)
  if (hash === '' || hash === '/') {
    currentView.value = 'home'
  } else if (hash === '/admin') {
    currentView.value = 'admin'
  } else if (hash === '/roadmap') {
    currentView.value = 'roadmap'
  } else if (hash.startsWith('/task/')) {
    currentView.value = 'task'
  } else if (hash === '/chat') {
    currentView.value = 'chat'
  } else {
    currentView.value = 'home'
  }
}

onMounted(() => {
  determineView()
  window.addEventListener('hashchange', determineView)
})

watch(() => window.location.hash, determineView)
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html,
body,
#app {
  height: 100%;
  width: 100%;
}

.app-container {
  height: 100%;
  width: 100%;
}
</style>


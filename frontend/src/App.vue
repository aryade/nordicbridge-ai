<template>
  <div class="app-container">
    <Home v-if="currentView === 'home'" />
    <PersonalizationView v-else-if="currentView === 'personalization'" />
    <RoadmapView v-else-if="currentView === 'roadmap'" />
    <TaskDetailView v-else-if="currentView === 'task'" />
    <ChatView v-else-if="currentView === 'chat'" />
    <AdminView v-else-if="currentView === 'admin'" />
    <LearningSystemView v-else-if="currentView === 'learning'" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import Home from './views/Home.vue'
import PersonalizationView from './views/PersonalizationView.vue'
import RoadmapView from './views/RoadmapView.vue'
import TaskDetailView from './views/TaskDetailView.vue'
import ChatView from './views/ChatView.vue'
import AdminView from './views/AdminView.vue'
import LearningSystemView from './views/LearningSystemView.vue'

const currentView = ref<'home' | 'personalization' | 'roadmap' | 'task' | 'chat' | 'admin' | 'learning'>('home')

function determineView() {
  const hash = window.location.hash.slice(1)
  if (hash === '' || hash === '/') {
    currentView.value = 'home'
  } else if (hash === '/personalization') {
    currentView.value = 'personalization'
  } else if (hash === '/admin') {
    currentView.value = 'admin'
  } else if (hash === '/learning') {
    currentView.value = 'learning'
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



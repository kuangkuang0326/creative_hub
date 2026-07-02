<template>
  <section class="container backend-shell">
    <BackendMenu />
    <div>
      <div class="page-title">
        <h1>草稿箱</h1>
        <span class="subtle">待发布作品状态管理</span>
      </div>
      <div class="draft-grid">
        <article v-for="work in drafts" :key="work.id" class="panel draft-card">
          <video v-if="work.coverVideo && !work.coverImage" :src="work.coverVideo" controls muted playsinline preload="metadata"></video>
          <img v-else :src="work.coverImage" :alt="work.title" />
          <h2>{{ work.title }}</h2>
          <p>{{ work.description }}</p>
          <div class="actions">
            <RouterLink class="btn ghost" :to="`/edit/${work.id}`">继续编辑</RouterLink>
            <button class="btn secondary" @click="publish(work)">发布</button>
            <button class="btn danger" @click="workStore.deleteWork(work.id)">删除</button>
          </div>
        </article>
      </div>
      <p v-if="!drafts.length" class="panel subtle">暂无草稿</p>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { ElMessage } from 'element-plus'
import BackendMenu from '../../components/BackendMenu.vue'
import { useWorkStore } from '../../stores/workStore'
import { useUserStore } from '../../stores/userStore'

const workStore = useWorkStore()
const userStore = useUserStore()
const drafts = computed(() => workStore.worksByAuthor(userStore.currentUserId).filter(work => work.status === 'draft'))

async function publish(work) {
  await workStore.updateWork(work.id, { ...work, status: 'published' })
  ElMessage.success('已发布')
}
</script>

<style scoped>
.draft-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 14px;
}
.draft-card img,
.draft-card video {
  display: block;
  width: 100%;
  height: auto;
  border-radius: 6px;
}
.draft-card video { background: #111; }
.draft-card h2 { margin-bottom: 8px; }
.draft-card p {
  color: var(--muted);
  line-height: 1.6;
}
.actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
</style>

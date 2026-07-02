<template>
  <section class="container">
    <div class="page-title">
      <h1>搜索结果</h1>
      <span class="subtle">关键词：{{ keyword || '全部' }}</span>
    </div>
    <div class="tabs">
      <button :class="{ active: tab === 'works' }" @click="tab = 'works'">作品 {{ workResults.length }}</button>
      <button :class="{ active: tab === 'users' }" @click="tab = 'users'">用户 {{ userResults.length }}</button>
    </div>
    <WorkList v-if="tab === 'works'" :works="workResults" />
    <div v-else class="user-grid">
      <UserCard v-for="user in userResults" :key="user.id" :user="user" :followed="interactionStore.hasFollowed(userStore.currentUserId, user.id)" @follow="follow" />
      <div v-if="!userResults.length" class="panel subtle">没有找到用户</div>
    </div>
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useWorkStore } from '../../stores/workStore'
import { useUserStore } from '../../stores/userStore'
import { useInteractionStore } from '../../stores/interactionStore'
import WorkList from '../../components/WorkList.vue'
import UserCard from '../../components/UserCard.vue'

const route = useRoute()
const tab = ref('works')
const workStore = useWorkStore()
const userStore = useUserStore()
const interactionStore = useInteractionStore()
const keyword = computed(() => String(route.query.q || '').trim().toLowerCase())
const workResults = computed(() => workStore.publishedWorks.filter(work => [work.title, work.description, work.categoryName, work.authorName, ...work.tags].join(' ').toLowerCase().includes(keyword.value)))
const userResults = computed(() => userStore.users.filter(user => [user.username, user.bio, ...user.skills].join(' ').toLowerCase().includes(keyword.value)))

async function follow(id) {
  try { await interactionStore.followUser(userStore.currentUserId, id) } catch (error) { ElMessage.warning(error.message) }
}
</script>

<style scoped>
.tabs {
  display: flex;
  gap: 10px;
  margin-bottom: 22px;
}
.tabs button {
  border: 1.5px solid var(--line-strong);
  border-radius: var(--radius-sm);
  background: transparent;
  font-family: var(--font-mono);
  font-size: var(--fs-sm);
  font-weight: 600;
  letter-spacing: 0.04em;
  color: var(--ink-soft);
  padding: 9px 18px;
  transition: all .16s ease;
}
.tabs button:hover { border-color: var(--ink); color: var(--ink); }
.tabs button.active {
  background: var(--ink);
  border-color: var(--ink);
  color: var(--paper);
}
.user-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 16px;
}
</style>

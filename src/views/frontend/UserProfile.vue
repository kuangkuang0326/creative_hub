<template>
  <section v-if="profile" class="container">
    <div class="profile panel">
      <img :src="profile.avatar" :alt="profile.username" />
      <div>
        <h1>{{ profile.username }}</h1>
        <p>{{ profile.bio }}</p>
        <div>
          <span v-for="skill in profile.skills" :key="skill" class="tag">{{ skill }}</span>
        </div>
        <a v-if="profile.website" :href="profile.website" target="_blank" class="subtle">{{ profile.website }}</a>
      </div>
      <button v-if="userStore.currentUserId !== profile.id" class="btn secondary" @click="follow">{{ followed ? '已关注' : '关注' }}</button>
    </div>

    <div class="metric-grid stats">
      <div class="panel metric-card">作品数<strong>{{ works.length }}</strong></div>
      <div class="panel metric-card">总浏览<strong>{{ totalViews }}</strong></div>
      <div class="panel metric-card">获赞数<strong>{{ totalLikes }}</strong></div>
      <div class="panel metric-card">粉丝<strong>{{ profile.followersCount }}</strong></div>
    </div>

    <div class="page-title">
      <h1>作品集</h1>
      <select v-model="filter">
        <option value="all">全部</option>
        <option v-for="category in categoryStore.categories" :key="category.id" :value="category.id">{{ category.name }}</option>
      </select>
    </div>
    <WorkList :works="filteredWorks" />
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../../stores/userStore'
import { useWorkStore } from '../../stores/workStore'
import { useCategoryStore } from '../../stores/categoryStore'
import { useInteractionStore } from '../../stores/interactionStore'
import WorkList from '../../components/WorkList.vue'

const route = useRoute()
const userStore = useUserStore()
const workStore = useWorkStore()
const categoryStore = useCategoryStore()
const interactionStore = useInteractionStore()
const filter = ref('all')

const profile = computed(() => userStore.userById(route.params.id))
const works = computed(() => workStore.worksByAuthor(route.params.id).filter(work => work.status === 'published'))
const filteredWorks = computed(() => filter.value === 'all' ? works.value : works.value.filter(work => work.categoryId === Number(filter.value)))
const totalViews = computed(() => works.value.reduce((sum, work) => sum + work.views, 0))
const totalLikes = computed(() => works.value.reduce((sum, work) => sum + work.likes, 0))
const followed = computed(() => interactionStore.hasFollowed(userStore.currentUserId, route.params.id))

async function follow() {
  try { await interactionStore.followUser(userStore.currentUserId, route.params.id) } catch (error) { ElMessage.warning(error.message) }
}
</script>

<style scoped>
.profile {
  display: grid;
  grid-template-columns: 110px 1fr auto;
  gap: 26px;
  align-items: center;
  margin-top: 32px;
  padding: 28px;
}
.profile > img {
  width: 110px;
  height: 110px;
  border-radius: 50%;
  object-fit: cover;
  border: 1.5px solid var(--ink);
  box-shadow: var(--offset-accent);
}
.profile h1 {
  margin: 0 0 8px;
  font-family: var(--font-serif);
  font-size: var(--fs-2xl);
  font-weight: 600;
  letter-spacing: -0.02em;
}
.profile p {
  margin: 0 0 12px;
  color: var(--ink-soft);
  font-size: var(--fs-base);
}
.profile a.subtle { color: var(--secondary-deep); }
.stats { margin-top: 16px; }
@media (max-width: 720px) {
  .profile { grid-template-columns: 1fr; justify-items: start; }
}
</style>

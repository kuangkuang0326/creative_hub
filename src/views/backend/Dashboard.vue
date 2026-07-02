<template>
  <section class="container backend-shell">
    <BackendMenu />
    <div>
      <div class="page-title">
        <div>
          <span class="eyebrow">STUDIO / 创作者中心</span>
          <h1>{{ userStore.currentUser.username }} 的工作台</h1>
        </div>
        <RouterLink class="btn secondary" to="/upload">上传新作品 →</RouterLink>
      </div>

      <div class="stat-row">
        <div class="stat">
          <span class="stat-label">Works / 总作品</span>
          <strong>{{ pad(myWorks.length) }}</strong>
        </div>
        <div class="stat">
          <span class="stat-label">Views / 总浏览</span>
          <strong>{{ totalViews.toLocaleString() }}</strong>
        </div>
        <div class="stat">
          <span class="stat-label">Likes / 总获赞</span>
          <strong>{{ totalLikes.toLocaleString() }}</strong>
        </div>
        <div class="stat">
          <span class="stat-label">Fans / 粉丝数</span>
          <strong>{{ userStore.currentUser.followersCount }}</strong>
        </div>
      </div>

      <div class="dashboard-grid">
        <div class="panel rates">
          <h2>数据统计</h2>
          <div class="rate">
            <span>平均点赞率</span><b>{{ likeRate }}<em>%</em></b>
          </div>
          <div class="rate">
            <span>互动率</span><b>{{ interactionRate }}<em>%</em></b>
          </div>
          <div class="rate">
            <span>粉丝增长率</span><b>{{ followerGrowth }}<em>%</em></b>
          </div>
        </div>
        <div class="panel comments">
          <h2>最新评论</h2>
          <ul v-if="latestComments.length">
            <li v-for="comment in latestComments" :key="comment.id">
              <strong>{{ comment.userName }}</strong>
              <span>{{ comment.content }}</span>
            </li>
          </ul>
          <p v-else class="empty">暂无评论</p>
          <RouterLink class="btn ghost drafts-link" to="/drafts">查看草稿箱</RouterLink>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import BackendMenu from '../../components/BackendMenu.vue'
import { useUserStore } from '../../stores/userStore'
import { useWorkStore } from '../../stores/workStore'
import { useInteractionStore } from '../../stores/interactionStore'

const userStore = useUserStore()
const workStore = useWorkStore()
const interactionStore = useInteractionStore()
const myWorks = computed(() => workStore.worksByAuthor(userStore.currentUserId))
const totalViews = computed(() => myWorks.value.reduce((sum, work) => sum + work.views, 0))
const totalLikes = computed(() => myWorks.value.reduce((sum, work) => sum + work.likes, 0))
const totalComments = computed(() => myWorks.value.reduce((sum, work) => sum + work.comments, 0))
const likeRate = computed(() => totalViews.value ? ((totalLikes.value / totalViews.value) * 100).toFixed(2) : '0.00')
const interactionRate = computed(() => totalViews.value ? (((totalLikes.value + totalComments.value) / totalViews.value) * 100).toFixed(2) : '0.00')
const followerGrowth = computed(() => ((userStore.currentUser.followersCount / Math.max(1, userStore.currentUser.followingCount)) * 100).toFixed(1))
const latestComments = computed(() => interactionStore.comments.filter(comment => myWorks.value.some(work => work.id === comment.workId)).slice(0, 5))
const pad = (n) => String(n).padStart(2, '0')
</script>

<style scoped>
.page-title .eyebrow { display: block; margin-bottom: 8px; }
.page-title h1 { font-size: var(--fs-2xl); }

.stat-row {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  border: 1.5px solid var(--ink);
  border-radius: var(--radius);
  overflow: hidden;
  background: var(--surface);
}
.stat {
  padding: 22px 24px;
  border-right: 1px solid var(--line);
}
.stat:last-child { border-right: 0; }
.stat-label {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
}
.stat strong {
  display: block;
  margin-top: 12px;
  font-family: var(--font-serif);
  font-size: 40px;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: var(--ink);
  line-height: 1;
  font-variation-settings: "opsz" 100, "WONK" 1;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.rate {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 16px;
  padding: 16px 0;
  border-bottom: 1px solid var(--line);
}
.rate:last-child { border-bottom: 0; }
.rate span { color: var(--ink-soft); font-size: var(--fs-sm); }
.rate b {
  font-family: var(--font-serif);
  font-size: 30px;
  font-weight: 600;
  color: var(--ink);
  letter-spacing: -0.02em;
  font-variation-settings: "opsz" 80, "WONK" 1;
}
.rate b em { font-style: normal; font-size: 16px; color: var(--accent-deep); margin-left: 2px; }

.comments ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
.comments li {
  display: grid;
  gap: 4px;
  padding: 12px 0;
  border-bottom: 1px solid var(--line);
}
.comments li strong { font-size: var(--fs-sm); color: var(--secondary-deep); font-weight: 600; }
.comments li span { font-size: var(--fs-sm); color: var(--ink-soft); }
.comments .empty { color: var(--muted); font-size: var(--fs-sm); }
.drafts-link { margin-top: 18px; }

@media (max-width: 760px) {
  .stat-row { grid-template-columns: repeat(2, 1fr); }
  .stat:nth-child(2) { border-right: 0; }
  .stat:nth-child(1), .stat:nth-child(2) { border-bottom: 1px solid var(--line); }
  .stat strong { font-size: 32px; }
  .dashboard-grid { grid-template-columns: 1fr; }
}
</style>

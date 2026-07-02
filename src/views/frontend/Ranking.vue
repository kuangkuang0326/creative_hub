<template>
  <section class="container">
    <div class="page-title">
      <div>
        <span class="eyebrow">Charts / 热度榜单</span>
        <h1>热门排行榜</h1>
      </div>
      <span class="subtle">热度 = 浏览 + 赞×8 + 评论×12</span>
    </div>
    <div class="ranking-layout">
      <div class="panel chart">
        <h2>热门作品 <span class="chart-tag">TOP 10</span></h2>
        <RouterLink v-for="(work, index) in hotWorks" :key="work.id" :to="`/work/${work.id}`" class="rank-row">
          <strong :class="{ top: index < 3 }">{{ pad(index + 1) }}</strong>
          <div class="thumb">
            <video v-if="work.coverVideo && !work.coverImage" :src="work.coverVideo" muted playsinline preload="metadata"></video>
            <img v-else :src="work.coverImage" :alt="work.title" />
          </div>
          <span class="row-title">{{ work.title }}</span>
          <em>{{ (work.views + work.likes * 8 + work.comments * 12).toLocaleString() }}</em>
        </RouterLink>
      </div>
      <div class="panel chart">
        <h2>人气创作者 <span class="chart-tag">TOP 10</span></h2>
        <RouterLink v-for="(user, index) in hotUsers" :key="user.id" :to="`/user/${user.id}`" class="rank-row">
          <strong :class="{ top: index < 3 }">{{ pad(index + 1) }}</strong>
          <div class="thumb avatar"><img :src="user.avatar" :alt="user.username" /></div>
          <span class="row-title">{{ user.username }}</span>
          <em>{{ user.followersCount }} 粉丝</em>
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { useWorkStore } from '../../stores/workStore'
import { useUserStore } from '../../stores/userStore'

const workStore = useWorkStore()
const userStore = useUserStore()
const hotWorks = computed(() => [...workStore.publishedWorks].sort((a, b) => b.views + b.likes * 8 + b.comments * 12 - (a.views + a.likes * 8 + a.comments * 12)).slice(0, 10))
const hotUsers = computed(() => [...userStore.users].sort((a, b) => b.followersCount + b.likesCount - (a.followersCount + a.likesCount)).slice(0, 10))
const pad = (n) => String(n).padStart(2, '0')
</script>

<style scoped>
.page-title .eyebrow { display: block; margin-bottom: 8px; }
.ranking-layout {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}
.chart h2 {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin: 0 0 8px;
  padding-bottom: 14px;
  border-bottom: 1.5px solid var(--ink);
  font-size: var(--fs-lg);
  font-weight: 600;
}
.chart-tag {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.16em;
  color: var(--muted);
}
.rank-row {
  display: grid;
  grid-template-columns: 40px 56px 1fr auto;
  gap: 16px;
  align-items: center;
  padding: 13px 8px;
  margin: 0 -8px;
  border-radius: var(--radius-sm);
  border-bottom: 1px solid var(--line);
  transition: background .15s ease, padding-left .15s ease;
}
.rank-row:last-child { border-bottom: 0; }
.rank-row:hover { background: var(--surface-muted); padding-left: 14px; }
.rank-row strong {
  font-family: var(--font-serif);
  font-size: 26px;
  font-weight: 600;
  color: var(--muted);
  letter-spacing: -0.02em;
  text-align: center;
  font-variation-settings: "opsz" 60, "WONK" 1;
}
.rank-row strong.top { color: var(--accent); }
.thumb {
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
  overflow: hidden;
  line-height: 0;
}
.thumb.avatar { border-radius: 50%; width: 46px; height: 46px; margin: 0 auto; }
.rank-row img,
.rank-row video {
  width: 56px;
  height: 44px;
  object-fit: cover;
}
.thumb.avatar img { width: 46px; height: 46px; }
.rank-row video { background: #111; }
.row-title {
  font-size: var(--fs-base);
  font-weight: 500;
  color: var(--ink);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.rank-row em {
  font-style: normal;
  font-family: var(--font-mono);
  font-size: var(--fs-sm);
  font-weight: 600;
  color: var(--secondary-deep);
}
@media (max-width: 760px) { .ranking-layout { grid-template-columns: 1fr; } }
</style>

<template>
  <div class="home">
    <!-- Editorial hero — annual masthead -->
    <header class="masthead">
      <div class="mast-meta">
        <span>创意作品年鉴</span>
        <span class="rule"></span>
        <span>No. 01 — MMXXV</span>
      </div>
      <h1 class="mast-title">
        <span class="tl-1">把校园里最好的设计，</span>
        <span class="tl-2">装订成一册。</span>
      </h1>
      <p class="mast-lead">像翻阅一本设计年鉴那样，发现、收藏并与创作者对话。</p>
      <dl class="mast-index">
        <div><dt>收录作品</dt><dd>{{ pad(workCount) }}</dd></div>
        <div><dt>创作者</dt><dd>{{ pad(creatorCount) }}</dd></div>
        <div><dt>分类</dt><dd>{{ pad(categoryStore.categories.length) }}</dd></div>
      </dl>
    </header>

    <!-- Feed toolbar -->
    <div class="feed-toolbar">
      <CategoryNav :categories="categoryStore.categories" />
      <div class="sort-tabs" aria-label="作品排序">
        <button :class="{ active: sortMode === 'recommend' }" @click="sortMode = 'recommend'">推荐</button>
        <button :class="{ active: sortMode === 'latest' }" @click="sortMode = 'latest'">最新</button>
        <button :class="{ active: sortMode === 'hot' }" @click="sortMode = 'hot'">热门</button>
      </div>
    </div>

    <div class="feed">
      <WorkList :works="visibleWorks" :max-columns="5" />
    </div>

    <div class="load-more">
      <button v-if="limit < sortedWorks.length" class="btn ghost" @click="limit += 10">加载更多作品</button>
      <span v-else class="feed-end">— 已抵达年鉴的最后一页 —</span>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useWorkStore } from '../../stores/workStore'
import { useCategoryStore } from '../../stores/categoryStore'
import WorkList from '../../components/WorkList.vue'
import CategoryNav from '../../components/CategoryNav.vue'

const workStore = useWorkStore()
const categoryStore = useCategoryStore()
const sortMode = ref('recommend')
const limit = ref(20)

workStore.ensureMasonrySeed()

const sortedWorks = computed(() => {
  const list = [...workStore.publishedWorks]
  if (sortMode.value === 'hot') return list.sort((a, b) => b.views + b.likes * 8 - (a.views + a.likes * 8))
  if (sortMode.value === 'recommend') return list.sort((a, b) => b.collects + b.comments * 2 - (a.collects + a.comments * 2))
  return list.sort((a, b) => b.publishTime - a.publishTime)
})
const visibleWorks = computed(() => sortedWorks.value.slice(0, limit.value))

const workCount = computed(() => workStore.publishedWorks.length)
const creatorCount = computed(() => new Set(workStore.publishedWorks.map(w => w.authorId)).size)
const pad = (n) => String(n).padStart(2, '0')
</script>

<style scoped>
.home {
  width: min(1480px, calc(100% - 56px));
  margin: 0 auto;
}

/* —— Hero masthead —— */
.masthead {
  padding: 48px 0 44px;
  border-bottom: 1.5px solid var(--ink);
  animation: rise-in 0.7s cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.mast-meta {
  display: flex;
  align-items: center;
  gap: 16px;
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--muted);
}
.mast-meta .rule { flex: 1 1 auto; height: 1px; max-width: 90px; background: var(--line-strong); }

.mast-title {
  margin: 26px 0 0;
  font-family: var(--font-serif);
  font-weight: 600;
  color: var(--ink);
  letter-spacing: 0;                       /* CJK reads cleaner without negative tracking */
  font-variation-settings: "opsz" 64, "SOFT" 0, "WONK" 0; /* clean serif — no wonky quirks */
}
/* setup line — smaller, quieter (上面一行小一点) */
.mast-title .tl-1 {
  display: block;
  font-size: clamp(26px, 3.4vw, 46px);
  font-weight: 500;
  line-height: 1.3;
  color: var(--ink);
  margin-bottom: 0.34em;                    /* 行间距大一点 — air between the two lines */
}
/* payoff line — big, upright, one clean accent (不要斜体) */
.mast-title .tl-2 {
  display: block;
  font-size: clamp(44px, 6.2vw, 80px);
  font-weight: 600;
  line-height: 1.12;
  font-style: normal;
  color: var(--accent-deep);
}

.mast-lead {
  margin: 24px 0 0;
  max-width: 46ch;
  font-size: var(--fs-md);
  line-height: 1.7;
  color: var(--ink-soft);
}

.mast-index {
  display: flex;
  gap: 44px;
  margin: 30px 0 0;
}
.mast-index div { display: grid; gap: 2px; }
.mast-index dt {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--muted);
}
.mast-index dd {
  margin: 0;
  font-family: var(--font-serif);
  font-size: 38px;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: var(--ink);
  line-height: 1;
  font-variation-settings: "opsz" 100, "WONK" 1;
}

/* —— Toolbar —— */
.feed-toolbar {
  display: flex;
  align-items: center;
  gap: 22px;
  margin: 26px 0 24px;
  padding: 10px 0;
}
.sort-tabs {
  flex: 0 0 auto;
  display: flex;
  gap: 6px;
  padding-left: 20px;
  border-left: 1px solid var(--line-strong);
}
.sort-tabs button {
  min-width: 44px;
  border: 0;
  border-bottom: 1.5px solid transparent;
  border-radius: 0;
  padding: 6px 6px;
  color: var(--muted);
  background: transparent;
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  font-weight: 600;
  letter-spacing: 0.06em;
  transition: color 0.16s ease, border-color 0.16s ease;
}
.sort-tabs button:hover { color: var(--ink); }
.sort-tabs button.active { color: var(--secondary-deep); border-bottom-color: var(--secondary); }

.feed { animation: rise-in 0.7s cubic-bezier(0.2, 0.8, 0.2, 1) 0.12s both; }

.load-more { text-align: center; margin-top: 44px; }
.feed-end {
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  letter-spacing: 0.14em;
  color: var(--muted);
}

@media (max-width: 820px) {
  .home { width: min(100% - 28px, 1480px); }
  .masthead { padding: 30px 0 28px; }
  .mast-index { gap: 30px; }
  .mast-index dd { font-size: 30px; }
  .feed-toolbar {
    align-items: stretch;
    flex-direction: column;
    gap: 12px;
    margin: 18px 0 16px;
  }
  .sort-tabs { padding-left: 0; border-left: 0; }
}
</style>

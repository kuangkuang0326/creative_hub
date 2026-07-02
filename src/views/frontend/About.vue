<template>
  <section class="container about">
    <header class="about-head">
      <span class="eyebrow">Colophon / 关于本刊</span>
      <h1 class="display">
        一本永不停刊的<br /><em>学生创意年鉴。</em>
      </h1>
    </header>

    <div class="about-body">
      <div class="lede">
        <p>
          CreativeHub 是面向数字媒体技术、视觉传达、UI 设计等专业学生的创意作品展示与社区交流平台。
        </p>
        <p>
          平台包含前台公开展示区与创作者中心，支持作品瀑布流浏览、分类标签筛选、多图作品详情、点赞收藏评论、关注创作者、上传与作品管理、数据统计以及草稿箱——像编排一本设计年鉴那样运营你的作品。
        </p>
      </div>

      <aside class="spec">
        <span class="spec-title">技术规格 / STACK</span>
        <ul>
          <li v-for="(item, i) in stack" :key="item"><i>{{ pad(i + 1) }}</i>{{ item }}</li>
        </ul>
      </aside>
    </div>
  </section>
</template>

<script setup>
const stack = [
  'Vue 3 · Composition API',
  'Vue Router 4 · 动态路由',
  'Pinia · 状态管理',
  'localStorage · 持久化',
  'Element Plus · 后台界面',
  'axios · 接口封装'
]
const pad = (n) => String(n).padStart(2, '0')
</script>

<style scoped>
.about-head {
  padding: 40px 0 32px;
  border-bottom: 1.5px solid var(--ink);
}
.about-head .eyebrow { display: block; margin-bottom: 20px; }
.about-head h1 {
  margin: 0;
  font-size: clamp(36px, 6vw, 76px);
  color: var(--ink);
}
.about-head em { font-style: italic; color: var(--accent); }

.about-body {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 48px;
  padding: 44px 0 24px;
}
.lede p {
  margin: 0 0 20px;
  font-size: var(--fs-lg);
  line-height: 1.8;
  color: var(--ink-soft);
}
.lede p:first-child {
  font-family: var(--font-serif);
  font-size: var(--fs-xl);
  color: var(--ink);
  line-height: 1.5;
}

.spec { border-left: 1.5px solid var(--ink); padding-left: 28px; }
.spec-title {
  display: block;
  margin-bottom: 18px;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  color: var(--muted);
}
.spec ul { list-style: none; margin: 0; padding: 0; }
.spec li {
  display: flex;
  align-items: baseline;
  gap: 14px;
  padding: 13px 0;
  border-bottom: 1px solid var(--line);
  font-size: var(--fs-base);
  color: var(--ink);
}
.spec li:last-child { border-bottom: 0; }
.spec li i {
  font-family: var(--font-mono);
  font-style: normal;
  font-size: 11px;
  color: var(--secondary-deep);
}

@media (max-width: 760px) {
  .about-body { grid-template-columns: 1fr; gap: 32px; }
  .spec { border-left: 0; padding-left: 0; border-top: 1px solid var(--line); padding-top: 24px; }
}
</style>

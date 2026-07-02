<template>
  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="colophon">
        <strong>CreativeHub</strong>
        <span class="tagline">创意作品展示与社区交流平台</span>
      </div>
      <nav class="foot-nav">
        <RouterLink to="/">发现</RouterLink>
        <RouterLink to="/ranking">排行榜</RouterLink>
        <RouterLink to="/about">关于</RouterLink>
        <RouterLink to="/dashboard">创作者中心</RouterLink>
      </nav>
      <span class="mark">© 2025 · SET IN FRAUNCES</span>
    </div>
  </footer>
</template>

<style scoped>
.site-footer {
  position: relative;
  z-index: 2;
  margin-top: 72px;
  padding: 40px 0 44px;
  color: var(--ink-soft);
  background: var(--ink);
  border-top: 1.5px solid var(--ink);
}

.footer-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  flex-wrap: wrap;
}

.colophon { display: grid; gap: 4px; }
.site-footer strong {
  font-family: var(--font-serif);
  font-size: 22px;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: var(--paper);
  font-variation-settings: "opsz" 60, "WONK" 1;
}
.tagline { font-size: var(--fs-sm); color: #93a2ad; }

.foot-nav { display: flex; gap: 22px; flex-wrap: wrap; }
.foot-nav a {
  font-size: var(--fs-sm);
  font-weight: 500;
  color: #aeb9c2;
  position: relative;
  transition: color 0.16s ease;
}
.foot-nav a:hover { color: var(--secondary); }

.mark {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  color: #7e8c99;
}

@media (max-width: 700px) {
  .footer-inner { flex-direction: column; align-items: flex-start; gap: 18px; }
}
</style>

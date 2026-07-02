<template>
  <aside class="backend-menu panel">
    <span class="menu-head">STUDIO / 目录</span>
    <RouterLink to="/dashboard"><i>01</i>仪表盘</RouterLink>
    <RouterLink to="/manage/works"><i>02</i>作品管理</RouterLink>
    <RouterLink to="/upload"><i>03</i>上传作品</RouterLink>
    <RouterLink to="/drafts"><i>04</i>草稿箱</RouterLink>
    <RouterLink to="/settings"><i>05</i>个人设置</RouterLink>
  </aside>
</template>

<style scoped>
.menu-head {
  display: block;
  padding: 4px 14px 12px;
  margin-bottom: 4px;
  border-bottom: 1px solid var(--line);
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.22em;
  color: var(--muted);
}
.backend-menu a {
  display: flex;
  align-items: center;
  gap: 12px;
}
.backend-menu a i {
  font-family: var(--font-mono);
  font-style: normal;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.06em;
  color: var(--muted);
  transition: color 0.15s ease;
}
.backend-menu a:hover i { color: var(--secondary-deep); }
.backend-menu a.router-link-active i { color: var(--accent); }
</style>

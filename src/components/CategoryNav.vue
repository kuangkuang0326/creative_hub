<template>
  <nav class="category-nav" aria-label="作品分类">
    <RouterLink class="category-link recommend" to="/">发现</RouterLink>
    <RouterLink v-for="category in categories" :key="category.id" class="category-link" :to="`/category/${category.id}`">
      {{ category.name }}
    </RouterLink>
    <RouterLink class="category-link" to="/ranking">排行榜</RouterLink>
  </nav>
</template>

<script setup>
defineProps({
  categories: { type: Array, default: () => [] }
})
</script>

<style scoped>
.category-nav {
  min-width: 0;
  flex: 1;
  display: flex;
  align-items: center;
  gap: 4px;
  overflow-x: auto;
  scrollbar-width: none;
}
.category-nav::-webkit-scrollbar { display: none; }

.category-link {
  flex: 0 0 auto;
  border-radius: var(--radius-sm);
  padding: 8px 15px;
  color: var(--ink-soft);
  font-size: var(--fs-base);
  font-weight: 600;
  white-space: nowrap;
  border: 1.5px solid transparent;
  transition: color 0.16s ease, background 0.16s ease, border-color 0.16s ease;
}
.category-link:hover {
  color: var(--secondary-deep);
  border-color: var(--secondary);
}
.category-link.router-link-exact-active {
  color: var(--ink);
  border-color: var(--ink);
}
.recommend.router-link-exact-active {
  color: var(--paper);
  background: var(--ink);
  border-color: var(--ink);
}

@media (max-width: 820px) {
  .category-link { padding: 7px 12px; font-size: var(--fs-sm); }
}
</style>

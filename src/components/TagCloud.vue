<template>
  <div class="tag-cloud">
    <RouterLink
      v-for="tag in tags"
      :key="tag.name"
      :to="`/tag/${encodeURIComponent(tag.name)}`"
      :style="{ fontSize: `${Math.min(22, 13 + tag.count * 2)}px` }"
    >
      # {{ tag.name }} <span>{{ tag.count }}</span>
    </RouterLink>
  </div>
</template>

<script setup>
defineProps({
  tags: { type: Array, default: () => [] }
})
</script>

<style scoped>
.tag-cloud {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.tag-cloud a {
  border: 1px solid var(--line-strong);
  border-radius: var(--radius-sm);
  background: transparent;
  color: var(--ink-soft);
  font-weight: 500;
  padding: 7px 14px;
  transition: border-color .16s ease, color .16s ease, background .16s ease, transform .16s ease;
}
.tag-cloud a:hover {
  border-color: var(--secondary);
  color: var(--secondary-deep);
  background: var(--secondary-soft);
  transform: translateY(-1px);
}
span {
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
}
</style>

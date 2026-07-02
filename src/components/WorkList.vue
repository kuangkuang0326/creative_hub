<template>
  <div v-if="works.length" class="work-grid" :style="{ '--column-count': columnCount }">
    <div v-for="(column, index) in masonryColumns" :key="index" class="work-column">
      <WorkCard v-for="work in column" :key="work.id" :work="work" />
    </div>
  </div>
  <div v-else class="empty panel">暂无作品</div>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import WorkCard from './WorkCard.vue'

const props = defineProps({
  works: { type: Array, default: () => [] },
  maxColumns: { type: Number, default: 4 }
})

const viewportWidth = ref(typeof window === 'undefined' ? 1280 : window.innerWidth)

const columnCount = computed(() => {
  if (viewportWidth.value <= 340) return 1
  if (viewportWidth.value <= 620) return Math.min(props.maxColumns, 2)
  if (viewportWidth.value <= 900) return Math.min(props.maxColumns, 3)
  if (viewportWidth.value <= 1280) return Math.min(props.maxColumns, 4)
  return props.maxColumns
})

const estimateHeight = (work) => {
  const ratio = Number(work.coverRatioValue) || 1.33
  const imageScore = 260 / ratio
  const textScore = Math.ceil((work.title?.length || 0) / 16) * 22
  return imageScore + textScore + 54
}

const masonryColumns = computed(() => {
  const columns = Array.from({ length: columnCount.value }, () => [])
  const heights = Array.from({ length: columnCount.value }, () => 0)

  props.works.forEach((work) => {
    const targetIndex = heights.indexOf(Math.min(...heights))
    columns[targetIndex].push(work)
    heights[targetIndex] += estimateHeight(work)
  })

  return columns
})

const updateWidth = () => {
  viewportWidth.value = window.innerWidth
}

onMounted(() => {
  updateWidth()
  window.addEventListener('resize', updateWidth)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', updateWidth)
})
</script>

<style scoped>
.work-grid {
  display: grid;
  grid-template-columns: repeat(var(--column-count), minmax(0, 1fr));
  gap: 18px;
  align-items: start;
}

.work-column {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.empty {
  text-align: center;
  color: var(--muted);
}

@media (max-width: 760px) {
  .work-grid { gap: 12px; }
  .work-column { gap: 20px; }
}
</style>

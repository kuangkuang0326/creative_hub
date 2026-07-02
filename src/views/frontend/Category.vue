<template>
  <section class="container">
    <div class="page-title">
      <div>
        <h1>{{ category?.name || '分类' }}</h1>
        <p class="subtle">{{ category?.description }}</p>
      </div>
      <select v-model="sortMode">
        <option value="latest">最新</option>
        <option value="hot">最热</option>
      </select>
    </div>
    <WorkList :works="works" />
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import { useWorkStore } from '../../stores/workStore'
import { useCategoryStore } from '../../stores/categoryStore'
import WorkList from '../../components/WorkList.vue'

const route = useRoute()
const sortMode = ref('latest')
const workStore = useWorkStore()
const categoryStore = useCategoryStore()

const category = computed(() => categoryStore.categoryById(route.params.id))
const works = computed(() => {
  const list = [...workStore.worksByCategory(route.params.id)]
  return sortMode.value === 'hot' ? list.sort((a, b) => b.likes - a.likes) : list.sort((a, b) => b.publishTime - a.publishTime)
})
</script>

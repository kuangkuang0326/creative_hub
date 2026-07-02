<template>
  <section class="container">
    <div class="page-title">
      <h1># {{ route.params.name }}</h1>
      <span class="subtle">{{ works.length }} 个相关作品</span>
    </div>
    <WorkList :works="works" />
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useWorkStore } from '../../stores/workStore'
import WorkList from '../../components/WorkList.vue'

const route = useRoute()
const workStore = useWorkStore()
const works = computed(() => workStore.worksByTag(route.params.name))
</script>

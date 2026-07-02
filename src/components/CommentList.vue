<template>
  <section class="comments">
    <h2>评论 {{ comments.length }}</h2>
    <article v-for="comment in visibleComments" :key="comment.id" class="comment">
      <img :src="comment.userAvatar" :alt="comment.userName" />
      <div>
        <strong>{{ comment.userName }}</strong>
        <p>{{ comment.content }}</p>
        <span>{{ relativeTime(comment.createTime) }}</span>
      </div>
    </article>
    <button v-if="comments.length > limit" class="btn ghost" @click="limit += 10">查看更多</button>
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { relativeTime } from '../utils/date'

const props = defineProps({
  comments: { type: Array, default: () => [] }
})

const limit = ref(10)
const visibleComments = computed(() => props.comments.slice(0, limit.value))
</script>

<style scoped>
.comments {
  display: grid;
  gap: 4px;
}
h2 { margin: 0 0 8px; font-size: var(--fs-lg); font-weight: 700; }
.comment {
  display: grid;
  grid-template-columns: 40px 1fr;
  gap: 12px;
  padding: 14px 0;
  border-bottom: 1px solid var(--line);
}
.comment:last-of-type { border-bottom: 0; }
.comment img {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  object-fit: cover;
}
.comment strong { font-size: var(--fs-sm); font-weight: 600; color: var(--text-strong); }
.comment p {
  margin: 5px 0;
  font-size: var(--fs-base);
  line-height: 1.65;
}
.comment span {
  color: var(--muted);
  font-size: var(--fs-xs);
}
</style>

<template>
  <article class="user-card panel">
    <RouterLink :to="`/user/${user.id}`" class="profile">
      <img :src="user.avatar" :alt="user.username" />
      <div>
        <h3>{{ user.username }}</h3>
        <p>{{ user.bio }}</p>
      </div>
    </RouterLink>
    <button class="btn ghost" @click="$emit('follow', user.id)">
      {{ followed ? '已关注' : '关注' }}
    </button>
  </article>
</template>

<script setup>
defineProps({
  user: { type: Object, required: true },
  followed: { type: Boolean, default: false }
})
defineEmits(['follow'])
</script>

<style scoped>
.user-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.profile {
  display: flex;
  align-items: center;
  min-width: 0;
  gap: 12px;
}
.profile img {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  object-fit: cover;
}
h3 { margin: 0 0 6px; }
p {
  margin: 0;
  color: var(--muted);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}
</style>

<template>
  <article class="work-card" @click="$router.push(`/work/${work.id}`)">
    <div class="cover">
      <video
        v-if="isVideoCover"
        :src="work.coverVideo"
        :style="mediaStyle"
        muted
        playsinline
        preload="metadata"
        @loadedmetadata="handleVideoLoad"
      ></video>
      <img
        v-else-if="work.coverImage"
        :src="work.coverImage"
        :alt="work.title"
        :style="mediaStyle"
        loading="lazy"
        @load="handleImageLoad"
      />
      <div v-else class="empty-cover">暂无封面</div>
      <span v-if="isVideoCover" class="media-type">VIDEO</span>
      <span class="view-tag">查看 →</span>
    </div>
    <div class="body">
      <div class="topline">
        <span class="cat">{{ work.categoryName }}</span>
        <span class="likes"><Heart :size="13" :fill="'none'" />{{ work.likes }}</span>
      </div>
      <h3>{{ work.title }}</h3>
      <RouterLink class="author" :to="`/user/${work.authorId}`" @click.stop>
        <img :src="work.authorAvatar" :alt="work.authorName" />
        <span>{{ work.authorName }}</span>
      </RouterLink>
    </div>
  </article>
</template>

<script setup>
import { computed, ref } from 'vue'
import { Heart } from '@lucide/vue'

const props = defineProps({
  work: { type: Object, required: true }
})

const measuredRatio = ref('')

const isVideoCover = computed(() => !props.work.coverImage && !!props.work.coverVideo)
const mediaStyle = computed(() => {
  const ratio = measuredRatio.value || props.work.coverRatio
  return ratio ? { aspectRatio: ratio } : {}
})

function handleImageLoad(event) {
  const image = event.target
  if (image.naturalWidth && image.naturalHeight) {
    measuredRatio.value = `${image.naturalWidth} / ${image.naturalHeight}`
  }
}

function handleVideoLoad(event) {
  const video = event.target
  if (video.videoWidth && video.videoHeight) {
    measuredRatio.value = `${video.videoWidth} / ${video.videoHeight}`
  }
}
</script>

<style scoped>
.work-card {
  cursor: pointer;
  min-width: 0;
  background: transparent;
}

.cover {
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-sm);
  border: 1.5px solid var(--ink);
  background: var(--paper-deep);
  transition: transform 0.2s cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 0.2s ease;
}

.work-card:hover .cover {
  transform: translate(-3px, -3px);
  box-shadow: var(--offset-ink);
}

.cover img,
.cover video {
  display: block;
  width: 100%;
  height: auto;
  transition: transform 0.4s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.cover video { background: #111; }

.work-card:hover .cover img,
.work-card:hover .cover video { transform: scale(1.04); }

.empty-cover {
  display: grid;
  min-height: 180px;
  place-items: center;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  letter-spacing: 0.1em;
  background: var(--paper-deep);
}

.media-type {
  position: absolute;
  left: 10px;
  top: 10px;
  border-radius: var(--radius-sm);
  padding: 4px 9px;
  color: var(--paper);
  background: var(--ink);
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.14em;
}

.view-tag {
  position: absolute;
  right: 0;
  bottom: 0;
  padding: 7px 12px;
  color: var(--paper);
  background: var(--secondary);
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.06em;
  border-top-left-radius: var(--radius-sm);
  transform: translateY(110%);
  transition: transform 0.22s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.work-card:hover .view-tag { transform: translateY(0); }

.body { padding: 12px 2px 2px; }

.topline {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 6px;
}
.cat {
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--secondary-deep);
}
.likes {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  color: var(--muted);
  white-space: nowrap;
}

.body h3 {
  margin: 0 0 10px;
  font-family: var(--font-serif);
  font-size: var(--fs-md);
  font-weight: 600;
  line-height: 1.28;
  letter-spacing: -0.01em;
  color: var(--ink);
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  overflow: hidden;
}

.author {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  color: var(--ink-soft);
  font-size: var(--fs-xs);
  font-weight: 500;
}
.author:hover { color: var(--secondary-deep); }
.author img {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  object-fit: cover;
  border: 1px solid var(--line-strong);
}
.author span {
  max-width: 120px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

@media (max-width: 560px) {
  .body { padding-top: 9px; }
  .body h3 { font-size: var(--fs-sm); }
  .author span { max-width: 80px; }
}
</style>

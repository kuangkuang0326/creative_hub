<template>
  <section v-if="work" class="container detail-layout">
    <div class="gallery panel">
      <img
        v-if="activeMedia?.type === 'image'"
        class="main-image"
        :src="activeMedia.src"
        :alt="work.title"
        @click="fullscreen = true"
      />
      <video
        v-else-if="activeMedia?.type === 'video'"
        class="main-image"
        :src="activeMedia.src"
        controls
        playsinline
        preload="metadata"
      ></video>
      <div class="thumbs">
        <button
          v-for="item in mediaItems"
          :key="item.id"
          :class="{ active: item.id === activeMediaId }"
          @click="activeMediaId = item.id"
        >
          <img v-if="item.type === 'image'" :src="item.src" :alt="work.title" />
          <video v-else :src="item.src" muted playsinline preload="metadata"></video>
        </button>
      </div>
    </div>

    <aside class="info panel">
      <span class="eyebrow">{{ work.categoryName }} · PLATE No.{{ work.id }}</span>
      <h1>{{ work.title }}</h1>
      <p class="description">{{ work.description }}</p>
      <div class="tag-group">
        <div class="tag-row">
          <RouterLink class="tag" :to="`/category/${work.categoryId}`">{{ work.categoryName }}</RouterLink>
          <RouterLink v-for="tag in work.tags" :key="tag" class="tag" :to="`/tag/${tag}`"># {{ tag }}</RouterLink>
        </div>
        <div v-if="work.toolsUsed?.length" class="tools">
          <span class="tools-label">使用工具</span>
          <span v-for="tool in work.toolsUsed" :key="tool" class="tool-chip">{{ tool }}</span>
        </div>
      </div>
      <p class="subtle">发布于 {{ formatDate(work.publishTime) }} · {{ work.views }} 次浏览</p>
      <div class="actions">
        <button class="action-btn like" :class="{ active: liked }" type="button" aria-label="点赞" @click="toggleLike">
          <Heart class="action-icon" :fill="liked ? 'currentColor' : 'none'" />
          <span>{{ work.likes }}</span>
        </button>
        <button class="action-btn collect" :class="{ active: collected }" type="button" aria-label="收藏" @click="toggleCollect">
          <Star class="action-icon" :fill="collected ? 'currentColor' : 'none'" />
          <span>{{ work.collects }}</span>
        </button>
        <button class="action-btn" type="button" aria-label="评论" @click="scrollToComments">
          <MessageCircle class="action-icon" />
          <span>{{ commentCount }}</span>
        </button>
        <button class="action-btn share" type="button" aria-label="分享" @click="shareWork">
          <Share2 class="action-icon" />
        </button>
      </div>
      <RouterLink class="author-card" :to="`/user/${work.authorId}`">
        <img :src="work.authorAvatar" :alt="work.authorName" />
        <div>
          <strong>{{ work.authorName }}</strong>
          <span>{{ author?.bio }}</span>
        </div>
      </RouterLink>
      <button v-if="userStore.currentUserId !== work.authorId" class="btn secondary" @click="toggleFollow">{{ followed ? '已关注' : '关注创作者' }}</button>
    </aside>

    <section ref="commentsPanel" class="panel comments-panel">
      <CommentList :comments="comments" />
      <form class="comment-form" @submit.prevent="submitComment">
        <textarea v-model.trim="commentText" :disabled="!userStore.isLoggedIn" maxlength="200" placeholder="登录后评论"></textarea>
        <button class="btn secondary" :disabled="!userStore.isLoggedIn">发送评论</button>
      </form>
    </section>

    <section class="recommend">
      <div class="page-title"><h1>相关推荐</h1></div>
      <WorkList :works="recommendWorks" />
    </section>

    <div v-if="fullscreen && activeMedia?.type === 'image'" class="fullscreen" @click="fullscreen = false">
      <img :src="activeMedia.src" :alt="work.title" />
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Heart, MessageCircle, Share2, Star } from '@lucide/vue'
import { useWorkStore } from '../../stores/workStore'
import { useUserStore } from '../../stores/userStore'
import { useInteractionStore } from '../../stores/interactionStore'
import { formatDate } from '../../utils/date'
import CommentList from '../../components/CommentList.vue'
import WorkList from '../../components/WorkList.vue'

const route = useRoute()
const workStore = useWorkStore()
const userStore = useUserStore()
const interactionStore = useInteractionStore()
const activeMediaId = ref('')
const fullscreen = ref(false)
const commentText = ref('')
const commentsPanel = ref(null)

const work = computed(() => workStore.workById(route.params.id))
const author = computed(() => userStore.userById(work.value?.authorId))
const comments = computed(() => interactionStore.commentsByWork(route.params.id))
const liked = computed(() => interactionStore.hasLiked(userStore.currentUserId, route.params.id))
const collected = computed(() => interactionStore.hasCollected(userStore.currentUserId, route.params.id))
const followed = computed(() => interactionStore.hasFollowed(userStore.currentUserId, work.value?.authorId))
const recommendWorks = computed(() => workStore.publishedWorks.filter(item => item.id !== work.value.id && (item.authorId === work.value.authorId || item.categoryId === work.value.categoryId)).slice(0, 6))
const commentCount = computed(() => comments.value.length || work.value?.comments || 0)
const mediaItems = computed(() => {
  const images = (work.value?.images || []).map((src, index) => ({
    id: `image-${index}`,
    type: 'image',
    src
  }))
  const videos = (work.value?.videos || []).map((video, index) => ({
    id: `video-${index}`,
    type: 'video',
    src: typeof video === 'string' ? video : video.url
  })).filter(item => item.src)
  return [...images, ...videos]
})
const activeMedia = computed(() => mediaItems.value.find(item => item.id === activeMediaId.value) || mediaItems.value[0])

function init() {
  workStore.incrementViews(route.params.id)
  activeMediaId.value = mediaItems.value[0]?.id || ''
  fullscreen.value = false
}

async function toggleLike() {
  try { await interactionStore.likeWork(userStore.currentUserId, route.params.id) } catch (error) { ElMessage.warning(error.message) }
}
async function toggleCollect() {
  try { await interactionStore.collectWork(userStore.currentUserId, route.params.id) } catch (error) { ElMessage.warning(error.message) }
}
function scrollToComments() {
  commentsPanel.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
async function shareWork() {
  const url = window.location.href
  try {
    if (navigator.share) {
      await navigator.share({ title: work.value.title, url })
    } else {
      await navigator.clipboard.writeText(url)
      ElMessage.success('链接已复制')
    }
  } catch (error) {
    if (error.name !== 'AbortError') ElMessage.warning('分享失败')
  }
}
async function toggleFollow() {
  try { await interactionStore.followUser(userStore.currentUserId, work.value.authorId) } catch (error) { ElMessage.warning(error.message) }
}
async function submitComment() {
  try {
    await interactionStore.addComment({ workId: route.params.id, userId: userStore.currentUserId, content: commentText.value })
    commentText.value = ''
  } catch (error) { ElMessage.warning(error.message) }
}

onMounted(init)
watch(() => route.params.id, init)
</script>

<style scoped>
.detail-layout {
  display: grid;
  grid-template-columns: minmax(0, 2fr) minmax(280px, 380px);
  gap: 20px;
  padding-top: 36px;
}
.gallery { padding: 16px; }
.main-image {
  width: 100%;
  max-height: 680px;
  object-fit: contain;
  background: var(--paper-deep);
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
}
video.main-image {
  display: block;
  background: #111;
}
.thumbs {
  display: flex;
  gap: 10px;
  margin-top: 14px;
  overflow-x: auto;
}
.thumbs button {
  border: 1.5px solid var(--line-strong);
  border-radius: var(--radius-sm);
  padding: 0;
  background: transparent;
  overflow: hidden;
  transition: border-color .15s ease, transform .15s ease;
}
.thumbs button:hover { border-color: var(--ink); transform: translateY(-2px); }
.thumbs button.active { border-color: var(--secondary); }
.thumbs img,
.thumbs video {
  width: 72px;
  height: 54px;
  object-fit: cover;
}
.info {
  display: grid;
  gap: 16px;
  align-content: start;
}
.info h1 {
  margin: 0;
  font-family: var(--font-serif);
  font-size: var(--fs-2xl);
  font-weight: 600;
  line-height: 1.15;
  letter-spacing: -0.02em;
}
.description { white-space: pre-line; color: var(--ink-soft); line-height: 1.85; }
.tag-group {
  display: grid;
  gap: 10px;
}
.tag-row {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.tag-row .tag {
  margin: 0;
  width: fit-content;
}
.tools {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.tools-label {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
}
.tool-chip {
  display: inline-flex;
  align-items: center;
  border-radius: var(--radius-sm);
  border: 1px solid var(--line-strong);
  padding: 4px 11px;
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  color: var(--ink-soft);
  background: var(--surface);
}
.actions {
  display: flex;
  align-items: center;
  gap: 22px;
  flex-wrap: wrap;
  padding: 6px 0;
  border-top: 1px solid var(--line);
  padding-top: 16px;
}
.action-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-width: 0;
  border: 0;
  padding: 0;
  color: var(--primary-soft);
  background: transparent;
  font-size: var(--fs-sm);
  font-weight: 500;
  line-height: 1;
  transition: color .18s ease, transform .18s ease;
}
.action-btn:hover {
  transform: translateY(-1px);
}
.action-btn:active {
  transform: scale(.96);
}
.action-icon {
  width: 19px;
  height: 19px;
  stroke-width: 1.8;
}
.action-btn { font-family: var(--font-mono); }
.action-btn.like.active {
  color: var(--accent);
}
.action-btn.collect.active {
  color: var(--secondary);
}
.action-btn.share {
  margin-left: 2px;
}
.author-card {
  display: grid;
  grid-template-columns: 52px 1fr;
  gap: 12px;
  align-items: center;
}
.author-card img {
  width: 52px;
  height: 52px;
  border-radius: 50%;
  object-fit: cover;
}
.author-card { border-radius: var(--radius-sm); padding: 16px; margin-top: 4px; background: var(--surface-muted); }
.author-card img { border: 1.5px solid var(--ink); }
.author-card strong { font-family: var(--font-serif); font-size: var(--fs-md); font-weight: 600; color: var(--ink); }
.author-card span {
  display: block;
  color: var(--muted);
  font-size: var(--fs-sm);
  margin-top: 4px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.comments-panel, .recommend { grid-column: 1 / -1; }
.comment-form {
  display: grid;
  gap: 12px;
  margin-top: 18px;
}
textarea {
  min-height: 92px;
  resize: vertical;
  border: 1px solid var(--line-strong);
  border-radius: var(--radius-sm);
  padding: 12px 14px;
  font-size: var(--fs-base);
  outline: none;
  transition: border-color .18s ease, box-shadow .18s ease;
}
textarea:focus {
  border-color: var(--secondary);
  box-shadow: 0 0 0 3px var(--secondary-tint);
}
.comment-form .btn { justify-self: end; }
.fullscreen {
  position: fixed;
  inset: 0;
  z-index: 60;
  display: grid;
  place-items: center;
  padding: 24px;
  background: rgba(0, 0, 0, .88);
}
.fullscreen img {
  max-height: 92vh;
  object-fit: contain;
}
@media (max-width: 900px) {
  .detail-layout { grid-template-columns: 1fr; }
  .info { position: static; }
}
</style>

import { defineStore } from 'pinia'
import { seedAll } from '../mock'
import { validateWork } from '../utils/validate'
import { useCategoryStore } from './categoryStore'
import { useUserStore } from './userStore'

function videoUrl(video) {
  return typeof video === 'string' ? video : video?.url
}

export const useWorkStore = defineStore('work', {
  state: () => ({
    works: seedAll().works,
    currentWork: null
  }),
  getters: {
    publishedWorks: state => state.works.filter(work => work.status === 'published'),
    draftWorks: state => state.works.filter(work => work.status === 'draft'),
    worksByCategory: state => categoryId => state.works.filter(work => work.categoryId === Number(categoryId) && work.status === 'published'),
    worksByAuthor: state => authorId => state.works.filter(work => work.authorId === Number(authorId)),
    worksByTag: state => tag => state.works.filter(work => work.status === 'published' && work.tags.includes(tag)),
    workById: state => id => state.works.find(work => work.id === Number(id))
  },
  actions: {
    async fetchWorks() {
      return this.works
    },
    ensureMasonrySeed() {
      // 空数据时才播种 mock，避免覆盖用户上传的作品
      if (!this.works.length) {
        this.works = seedAll().works
        useCategoryStore().refreshCounts(this.works)
        return
      }
      // 给缺少图片元信息的旧作品补空数组，真实比例交给图片加载后计算
      let patched = false
      this.works = this.works.map(work => {
        if (Array.isArray(work.imageMetas) && Array.isArray(work.videos) && Array.isArray(work.videoMetas)) return work
        patched = true
        return {
          ...work,
          imageMetas: work.imageMetas || [],
          videos: work.videos || [],
          videoMetas: work.videoMetas || [],
          coverVideo: work.coverVideo || '',
          mediaType: work.mediaType || 'image'
        }
      })
      if (patched) useCategoryStore().refreshCounts(this.works)
    },
    async getWorkById(id) {
      this.currentWork = this.workById(id) || null
      return this.currentWork
    },
    async createWork(work) {
      const message = validateWork(work)
      if (message) throw new Error(message)
      const categoryStore = useCategoryStore()
      const userStore = useUserStore()
      const category = categoryStore.categoryById(work.categoryId)
      const user = userStore.currentUser
      if (!user) throw new Error('请先登录')
      const coverVideo = videoUrl(work.videos?.[0]) || ''
      const coverMeta = work.imageMetas?.[0] || work.videoMetas?.[0]
      const record = {
        ...work,
        id: Date.now(),
        categoryId: Number(work.categoryId),
        categoryName: category?.name || '',
        images: work.images || [],
        videos: work.videos || [],
        coverImage: work.images?.[0] || '',
        coverVideo,
        mediaType: work.images?.length ? 'image' : 'video',
        coverRatio: work.coverRatio || coverMeta?.ratio,
        coverRatioValue: work.coverRatioValue || coverMeta?.ratioValue,
        imageMetas: work.imageMetas || [],
        videoMetas: work.videoMetas || [],
        authorId: user.id,
        authorName: user.username,
        authorAvatar: user.avatar,
        views: 0,
        likes: 0,
        collects: 0,
        comments: 0,
        createTime: Date.now(),
        updateTime: Date.now(),
        publishTime: work.status === 'published' ? Date.now() : null
      }
      this.works.unshift(record)
      categoryStore.refreshCounts(this.works)
      userStore.adjustStats(user.id, { worksCount: this.worksByAuthor(user.id).length })
      return record
    },
    async updateWork(id, updates) {
      const target = this.workById(id)
      if (!target) throw new Error('作品不存在')
      const next = { ...target, ...updates, id: Number(id), updateTime: Date.now() }
      if (next.status === 'published' && !next.publishTime) next.publishTime = Date.now()
      const message = validateWork(next)
      if (message) throw new Error(message)
      const categoryStore = useCategoryStore()
      const category = categoryStore.categoryById(next.categoryId)
      next.categoryName = category?.name || next.categoryName
      next.images = next.images || []
      next.videos = next.videos || []
      next.imageMetas = next.imageMetas || []
      next.videoMetas = next.videoMetas || []
      next.coverImage = next.images[0] || ''
      next.coverVideo = videoUrl(next.videos[0]) || ''
      next.mediaType = next.images.length ? 'image' : 'video'
      next.coverRatio = next.imageMetas?.[0]?.ratio || next.videoMetas?.[0]?.ratio || next.coverRatio
      next.coverRatioValue = next.imageMetas?.[0]?.ratioValue || next.videoMetas?.[0]?.ratioValue || next.coverRatioValue
      this.works = this.works.map(work => work.id === Number(id) ? next : work)
      this.currentWork = next
      categoryStore.refreshCounts(this.works)
      return next
    },
    async deleteWork(id) {
      const target = this.workById(id)
      this.works = this.works.filter(work => work.id !== Number(id))
      useCategoryStore().refreshCounts(this.works)
      if (target) {
        const userStore = useUserStore()
        userStore.adjustStats(target.authorId, { worksCount: this.worksByAuthor(target.authorId).length })
      }
    },
    incrementViews(id) {
      const work = this.workById(id)
      if (work) {
        work.views += 1
        this.currentWork = work
      }
    },
    adjustCounter(id, key, delta) {
      const work = this.workById(id)
      if (work) {
        work[key] = Math.max(0, (work[key] || 0) + delta)
        this.currentWork = work
      }
    }
  },
  persist: true
})

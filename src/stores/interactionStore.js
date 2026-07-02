import { defineStore } from 'pinia'
import { seedAll } from '../mock'
import { useUserStore } from './userStore'
import { useWorkStore } from './workStore'

export const useInteractionStore = defineStore('interaction', {
  state: () => ({
    likes: [],
    collects: [],
    comments: seedAll().comments,
    follows: [],
    votes: []
  }),
  getters: {
    hasLiked: state => (userId, workId) => state.likes.some(item => item.userId === Number(userId) && item.workId === Number(workId)),
    hasCollected: state => (userId, workId) => state.collects.some(item => item.userId === Number(userId) && item.workId === Number(workId)),
    hasFollowed: state => (followerId, followingId) => state.follows.some(item => item.followerId === Number(followerId) && item.followingId === Number(followingId)),
    commentsByWork: state => workId => state.comments.filter(item => item.workId === Number(workId)).sort((a, b) => b.createTime - a.createTime),
    collectedWorkIds: state => userId => state.collects.filter(item => item.userId === Number(userId)).map(item => item.workId)
  },
  actions: {
    requireLogin(userId) {
      if (!userId) throw new Error('请先登录')
    },
    async likeWork(userId, workId) {
      this.requireLogin(userId)
      const existed = this.hasLiked(userId, workId)
      if (existed) {
        this.likes = this.likes.filter(item => !(item.userId === Number(userId) && item.workId === Number(workId)))
        useWorkStore().adjustCounter(workId, 'likes', -1)
      } else {
        this.likes.push({ userId: Number(userId), workId: Number(workId), createTime: Date.now() })
        useWorkStore().adjustCounter(workId, 'likes', 1)
      }
    },
    async collectWork(userId, workId) {
      this.requireLogin(userId)
      const existed = this.hasCollected(userId, workId)
      if (existed) {
        this.collects = this.collects.filter(item => !(item.userId === Number(userId) && item.workId === Number(workId)))
        useWorkStore().adjustCounter(workId, 'collects', -1)
      } else {
        this.collects.push({ userId: Number(userId), workId: Number(workId), createTime: Date.now() })
        useWorkStore().adjustCounter(workId, 'collects', 1)
      }
    },
    async addComment(comment) {
      this.requireLogin(comment.userId)
      if (!comment.content || comment.content.length > 200) throw new Error('评论内容为 1-200 个字符')
      const user = useUserStore().userById(comment.userId)
      const record = {
        id: Date.now(),
        workId: Number(comment.workId),
        userId: Number(comment.userId),
        userName: user?.username || '匿名用户',
        userAvatar: user?.avatar || '',
        content: comment.content,
        createTime: Date.now()
      }
      this.comments.unshift(record)
      useWorkStore().adjustCounter(comment.workId, 'comments', 1)
      return record
    },
    async followUser(followerId, followingId) {
      this.requireLogin(followerId)
      if (Number(followerId) === Number(followingId)) throw new Error('不能关注自己')
      const userStore = useUserStore()
      const existed = this.hasFollowed(followerId, followingId)
      const follower = userStore.userById(followerId)
      const following = userStore.userById(followingId)
      if (existed) {
        this.follows = this.follows.filter(item => !(item.followerId === Number(followerId) && item.followingId === Number(followingId)))
        userStore.adjustStats(followerId, { followingCount: Math.max(0, follower.followingCount - 1) })
        userStore.adjustStats(followingId, { followersCount: Math.max(0, following.followersCount - 1) })
      } else {
        this.follows.push({ followerId: Number(followerId), followingId: Number(followingId), createTime: Date.now() })
        userStore.adjustStats(followerId, { followingCount: follower.followingCount + 1 })
        userStore.adjustStats(followingId, { followersCount: following.followersCount + 1 })
      }
    },
    voteWork(userId, workId) {
      this.requireLogin(userId)
      this.votes = this.votes.filter(item => item.userId !== Number(userId))
      this.votes.push({ userId: Number(userId), workId: Number(workId), createTime: Date.now() })
    }
  },
  persist: true
})

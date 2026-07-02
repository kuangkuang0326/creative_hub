import { defineStore } from 'pinia'
import { seedAll } from '../mock'
import { emailReg } from '../utils/validate'

export const useUserStore = defineStore('user', {
  state: () => ({
    users: seedAll().users,
    currentUser: null,
    isLoggedIn: false
  }),
  getters: {
    currentUserId: state => state.currentUser?.id || null,
    userById: state => id => state.users.find(user => user.id === Number(id))
  },
  actions: {
    async login(account, password) {
      const user = this.users.find(item => (item.email === account || item.username === account) && item.password === password)
      if (!user) throw new Error('账号或密码错误')
      user.lastLogin = Date.now()
      this.currentUser = { ...user }
      this.isLoggedIn = true
      return user
    },
    async register(userData) {
      if (!userData.username || userData.username.length < 3 || userData.username.length > 20) throw new Error('用户名长度为 3-20 个字符')
      if (!emailReg.test(userData.email)) throw new Error('邮箱格式不正确')
      if (!userData.password || userData.password.length < 6) throw new Error('密码至少 6 位')
      if (this.users.some(user => user.username === userData.username || user.email === userData.email)) throw new Error('用户名或邮箱已存在')
      const user = {
        id: Date.now(),
        username: userData.username,
        email: userData.email,
        password: userData.password,
        avatar: `https://i.pravatar.cc/160?u=${encodeURIComponent(userData.email)}`,
        bio: '新的 CreativeHub 创作者',
        skills: [],
        website: '',
        worksCount: 0,
        likesCount: 0,
        viewsCount: 0,
        followersCount: 0,
        followingCount: 0,
        createTime: Date.now(),
        lastLogin: Date.now()
      }
      this.users.push(user)
      this.currentUser = { ...user }
      this.isLoggedIn = true
      return user
    },
    logout() {
      this.currentUser = null
      this.isLoggedIn = false
    },
    async updateProfile(updates) {
      if (!this.currentUser) throw new Error('请先登录')
      this.users = this.users.map(user => user.id === this.currentUser.id ? { ...user, ...updates } : user)
      this.currentUser = { ...this.currentUser, ...updates }
    },
    adjustStats(userId, updates) {
      this.users = this.users.map(user => user.id === Number(userId) ? { ...user, ...updates } : user)
      if (this.currentUser?.id === Number(userId)) this.currentUser = { ...this.currentUser, ...updates }
    }
  },
  persist: true
})

import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/userStore'

const routes = [
  { path: '/', name: 'home', component: () => import('../views/frontend/Home.vue') },
  { path: '/work/:id', name: 'work-detail', component: () => import('../views/frontend/WorkDetail.vue') },
  { path: '/category/:id', name: 'category', component: () => import('../views/frontend/Category.vue') },
  { path: '/tag/:name', name: 'tag', component: () => import('../views/frontend/Tag.vue') },
  { path: '/search', name: 'search', component: () => import('../views/frontend/Search.vue') },
  { path: '/user/:id', name: 'user-profile', component: () => import('../views/frontend/UserProfile.vue') },
  { path: '/ranking', name: 'ranking', component: () => import('../views/frontend/Ranking.vue') },
  { path: '/about', name: 'about', component: () => import('../views/frontend/About.vue') },
  { path: '/login', name: 'login', component: () => import('../views/backend/Login.vue') },
  { path: '/dashboard', name: 'dashboard', meta: { requiresAuth: true }, component: () => import('../views/backend/Dashboard.vue') },
  { path: '/manage/works', name: 'manage-works', meta: { requiresAuth: true }, component: () => import('../views/backend/WorkManage.vue') },
  { path: '/upload', name: 'upload', meta: { requiresAuth: true }, component: () => import('../views/backend/WorkUpload.vue') },
  { path: '/edit/:id', name: 'edit-work', meta: { requiresAuth: true }, component: () => import('../views/backend/WorkEdit.vue') },
  { path: '/drafts', name: 'drafts', meta: { requiresAuth: true }, component: () => import('../views/backend/Draft.vue') },
  { path: '/settings', name: 'settings', meta: { requiresAuth: true }, component: () => import('../views/backend/Settings.vue') },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 })
})

router.beforeEach(to => {
  const userStore = useUserStore()
  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    return { path: '/login', query: { redirect: to.fullPath } }
  }
  return true
})

export default router

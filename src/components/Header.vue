<template>
  <header class="site-header">
    <div class="header-inner">
      <RouterLink class="brand" to="/">
        <span class="brand-mark">CreativeHub</span>
        <span class="brand-sub">创意作品年鉴 / EST. 2025</span>
      </RouterLink>

      <form class="search" @submit.prevent="goSearch">
        <Search class="search-icon" :size="17" />
        <input v-model.trim="keyword" placeholder="检索作品 · 创作者" />
        <button type="submit" aria-label="搜索">
          <span>GO</span>
        </button>
      </form>

      <div class="user-entry">
        <RouterLink class="header-link" :to="userStore.isLoggedIn ? '/dashboard' : '/login'">创作者中心</RouterLink>
        <RouterLink class="header-link about-link" to="/about">关于</RouterLink>
        <RouterLink v-if="userStore.isLoggedIn" class="avatar-link" :to="`/user/${userStore.currentUserId}`">
          <img :src="userStore.currentUser.avatar" alt="用户头像" />
        </RouterLink>
        <RouterLink v-else class="login-link" to="/login">登录<span class="arrow">→</span></RouterLink>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Search } from '@lucide/vue'
import { useUserStore } from '../stores/userStore'

const router = useRouter()
const userStore = useUserStore()
const keyword = ref('')

function goSearch() {
  router.push({ path: '/search', query: { q: keyword.value } })
}
</script>

<style scoped>
.site-header {
  position: fixed;
  inset: 0 0 auto;
  z-index: 30;
  height: 84px;
  background: rgba(236, 240, 241, 0.85);
  border-bottom: 1.5px solid var(--ink);
  backdrop-filter: saturate(150%) blur(14px);
  -webkit-backdrop-filter: saturate(150%) blur(14px);
}

.header-inner {
  width: min(1480px, calc(100% - 56px));
  height: 100%;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(200px, 1fr) minmax(300px, 560px) minmax(240px, 1fr);
  align-items: center;
  gap: 40px;
}

/* —— Masthead brand —— */
.brand {
  justify-self: start;
  display: grid;
  gap: 2px;
  line-height: 1;
}
.brand-mark {
  font-family: var(--font-serif);
  font-weight: 600;
  font-size: 27px;
  letter-spacing: -0.03em;
  color: var(--ink);
  font-variation-settings: "opsz" 60, "WONK" 1;
}
.brand-sub {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  color: var(--muted);
}
.brand:hover .brand-mark { color: var(--secondary-deep); }

/* —— Search —— */
.search {
  position: relative;
  display: flex;
  align-items: center;
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
  background: var(--surface);
  padding-left: 14px;
  transition: box-shadow 0.16s ease;
}
.search:focus-within { box-shadow: var(--offset-ink); }
.search-icon { color: var(--ink); flex: 0 0 auto; }
.search input {
  flex: 1;
  min-width: 0;
  border: 0;
  background: transparent;
  padding: 11px 12px;
  outline: none;
  font-size: var(--fs-base);
  color: var(--ink);
}
.search input::placeholder { color: var(--muted); }
.search button {
  flex: 0 0 auto;
  align-self: stretch;
  border: 0;
  border-left: 1.5px solid var(--ink);
  background: var(--ink);
  color: var(--paper);
  padding: 0 16px;
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.14em;
  transition: background 0.16s ease;
}
.search button:hover { background: var(--secondary); }

/* —— Right side —— */
.user-entry {
  justify-self: end;
  display: flex;
  align-items: center;
  gap: 26px;
}
.header-link,
.login-link {
  font-size: var(--fs-sm);
  font-weight: 600;
  color: var(--ink);
  white-space: nowrap;
  position: relative;
}
.header-link::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -5px;
  width: 100%;
  height: 1.5px;
  background: var(--secondary);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.22s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.header-link:hover { color: var(--secondary-deep); }
.header-link:hover::after { transform: scaleX(1); }

.login-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
  padding: 8px 15px;
  transition: background 0.16s ease, color 0.16s ease;
}
.login-link:hover { background: var(--ink); color: var(--paper); }
.login-link .arrow { transition: transform 0.18s ease; }
.login-link:hover .arrow { transform: translateX(3px); }

.avatar-link img {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  object-fit: cover;
  border: 1.5px solid var(--ink);
  transition: box-shadow 0.16s ease;
}
.avatar-link img:hover { box-shadow: var(--offset-accent); }

@media (max-width: 820px) {
  .site-header { height: 66px; }
  .header-inner {
    width: min(100% - 28px, 1480px);
    grid-template-columns: auto minmax(0, 1fr) auto;
    gap: 14px;
  }
  .brand-sub { display: none; }
  .brand-mark { font-size: 21px; }
  .search input { padding: 9px 10px; font-size: var(--fs-sm); }
  .search button { padding: 0 12px; }
  .user-entry { gap: 12px; }
  .header-link,
  .about-link { display: none; }
}
</style>

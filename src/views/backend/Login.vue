<template>
  <section class="login-page">
    <div class="login-frame">
      <!-- Editorial manifesto panel -->
      <aside class="manifesto">
        <span class="m-eyebrow">CreativeHub · Studio Access</span>
        <h2 class="m-title display">
          走进<br /><em>创作者</em><br />的工作台。
        </h2>
        <p class="m-lead">上传、编排并追踪你的作品数据——从草稿到年鉴收录的每一步。</p>
        <ul class="m-list">
          <li><i>01</i>作品与草稿管理</li>
          <li><i>02</i>浏览、点赞与互动统计</li>
          <li><i>03</i>粉丝增长与个人主页</li>
        </ul>
      </aside>

      <!-- Auth form -->
      <div class="login-card">
        <span class="eyebrow">{{ mode === 'login' ? 'Sign In / 登录' : 'Register / 注册' }}</span>
        <h1>{{ mode === 'login' ? '欢迎回来' : '创建创作者账号' }}</h1>
        <el-form label-position="top" @submit.prevent>
          <el-form-item v-if="mode === 'register'" label="用户名">
            <el-input v-model.trim="form.username" placeholder="3-20 个字符" />
          </el-form-item>
          <el-form-item label="邮箱或用户名">
            <el-input v-model.trim="form.account" placeholder="user1@creativehub.edu" />
          </el-form-item>
          <el-form-item v-if="mode === 'register'" label="邮箱">
            <el-input v-model.trim="form.email" placeholder="name@example.com" />
          </el-form-item>
          <el-form-item label="密码">
            <el-input v-model="form.password" type="password" show-password placeholder="至少 6 位" />
          </el-form-item>
          <el-form-item v-if="mode === 'register'" label="确认密码">
            <el-input v-model="form.confirm" type="password" show-password />
          </el-form-item>
          <el-checkbox v-if="mode === 'login'" v-model="remember">记住我</el-checkbox>
          <button class="btn secondary submit" @click="submit">{{ mode === 'login' ? '登录 →' : '注册 →' }}</button>
        </el-form>
        <p class="switch">
          {{ mode === 'login' ? '没有账号？' : '已有账号？' }}
          <button class="link" @click="switchMode">{{ mode === 'login' ? '立即注册' : '去登录' }}</button>
        </p>
        <p class="demo">演示账号 · user1@creativehub.edu / 123456</p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../../stores/userStore'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const mode = ref('login')
const remember = ref(true)
const form = reactive({ username: '', account: 'user1@creativehub.edu', email: '', password: '123456', confirm: '' })

function switchMode() {
  mode.value = mode.value === 'login' ? 'register' : 'login'
}

async function submit() {
  try {
    if (mode.value === 'login') {
      await userStore.login(form.account, form.password)
    } else {
      if (form.password !== form.confirm) throw new Error('两次密码不一致')
      await userStore.register({ username: form.username, email: form.email, password: form.password })
    }
    ElMessage.success('操作成功')
    router.push(route.query.redirect || '/dashboard')
  } catch (error) {
    ElMessage.error(error.message)
  }
}
</script>

<style scoped>
.login-page {
  min-height: calc(100vh - 150px);
  display: grid;
  place-items: center;
  padding: 44px 24px;
}

.login-frame {
  width: min(960px, 100%);
  display: grid;
  grid-template-columns: 1fr 1fr;
  border: 1.5px solid var(--ink);
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow-md);
  background: var(--surface);
}

/* —— Manifesto (ink) —— */
.manifesto {
  padding: 48px 44px;
  background: var(--ink);
  color: var(--paper);
  display: flex;
  flex-direction: column;
}
.m-eyebrow {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: #8fa0ad;
}
.m-title {
  margin: 22px 0 0;
  font-size: clamp(34px, 4vw, 52px);
  color: var(--paper);
  line-height: 1.02;
}
.m-title em { font-style: italic; color: var(--accent); }
.m-lead {
  margin: 22px 0 auto;
  max-width: 30ch;
  font-size: var(--fs-base);
  line-height: 1.7;
  color: #aeb9c2;
}
.m-list {
  list-style: none;
  margin: 32px 0 0;
  padding: 20px 0 0;
  border-top: 1px solid rgba(255, 255, 255, 0.12);
  display: grid;
  gap: 12px;
}
.m-list li {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: var(--fs-sm);
  color: #c3d0d8;
}
.m-list i {
  font-family: var(--font-mono);
  font-style: normal;
  font-size: 11px;
  color: var(--accent);
}

/* —— Form —— */
.login-card { padding: 48px 44px; }
.login-card h1 {
  margin: 10px 0 26px;
  font-size: var(--fs-2xl);
  font-weight: 600;
}
.submit { width: 100%; margin-top: 18px; }
.switch { margin-top: 22px; font-size: var(--fs-sm); color: var(--ink-soft); }
.link {
  border: 0;
  background: transparent;
  color: var(--secondary-deep);
  font-weight: 600;
  padding: 0;
  text-decoration: underline;
  text-underline-offset: 3px;
}
.demo {
  margin: 14px 0 0;
  font-family: var(--font-mono);
  font-size: var(--fs-xs);
  letter-spacing: 0.04em;
  color: var(--muted);
}

@media (max-width: 760px) {
  .login-frame { grid-template-columns: 1fr; width: min(440px, 100%); }
  .manifesto { display: none; }
  .login-card { padding: 36px 28px; }
}
</style>

<template>
  <section class="container backend-shell">
    <BackendMenu />
    <div>
      <div class="page-title"><h1>个人设置</h1></div>
      <el-form class="panel" label-position="top">
        <el-form-item label="头像 URL">
          <el-input v-model="form.avatar" />
        </el-form-item>
        <el-form-item label="昵称">
          <el-input v-model.trim="form.username" />
        </el-form-item>
        <el-form-item label="个人简介">
          <el-input v-model.trim="form.bio" type="textarea" maxlength="200" show-word-limit />
        </el-form-item>
        <el-form-item label="技能标签">
          <el-select v-model="form.skills" multiple filterable allow-create default-first-option>
            <el-option v-for="skill in skillOptions" :key="skill" :label="skill" :value="skill" />
          </el-select>
        </el-form-item>
        <el-form-item label="个人网站">
          <el-input v-model.trim="form.website" />
        </el-form-item>
        <div class="actions">
          <button type="button" class="btn secondary" @click="save">保存资料</button>
          <button type="button" class="btn ghost" @click="logout">退出登录</button>
        </div>
      </el-form>
    </div>
  </section>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import BackendMenu from '../../components/BackendMenu.vue'
import { useUserStore } from '../../stores/userStore'

const router = useRouter()
const userStore = useUserStore()
const skillOptions = ['Figma', 'Photoshop', 'Illustrator', 'After Effects', 'Premiere', 'Blender', 'Procreate', '摄影']
const form = reactive(JSON.parse(JSON.stringify(userStore.currentUser)))

async function save() {
  await userStore.updateProfile(form)
  ElMessage.success('资料已保存')
}

function logout() {
  userStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.actions {
  display: flex;
  gap: 10px;
}
</style>

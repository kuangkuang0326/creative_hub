<template>
  <section class="container backend-shell">
    <BackendMenu />
    <div>
      <div class="page-title">
        <h1>作品管理</h1>
        <RouterLink class="btn secondary" to="/upload">上传作品</RouterLink>
      </div>
      <div class="panel filters">
        <el-input v-model="keyword" placeholder="搜索标题" clearable />
        <el-select v-model="categoryId" placeholder="分类" clearable>
          <el-option v-for="category in categoryStore.categories" :key="category.id" :label="category.name" :value="category.id" />
        </el-select>
        <el-select v-model="status" placeholder="状态" clearable>
          <el-option label="已发布" value="published" />
          <el-option label="草稿" value="draft" />
        </el-select>
        <el-select v-model="sortKey" placeholder="排序">
          <el-option label="时间" value="updateTime" />
          <el-option label="浏览量" value="views" />
          <el-option label="点赞数" value="likes" />
        </el-select>
      </div>
        <el-table :data="pagedWorks" class="table" border>
        <el-table-column label="封面" width="90">
          <template #default="{ row }">
            <video v-if="row.coverVideo && !row.coverImage" class="thumb" :src="row.coverVideo" muted playsinline preload="metadata"></video>
            <img v-else class="thumb" :src="row.coverImage" :alt="row.title" />
          </template>
        </el-table-column>
        <el-table-column prop="title" label="标题" min-width="180" />
        <el-table-column prop="categoryName" label="分类" width="110" />
        <el-table-column label="状态" width="100">
          <template #default="{ row }"><el-tag :type="row.status === 'published' ? 'success' : 'info'">{{ row.status === 'published' ? '已发布' : '草稿' }}</el-tag></template>
        </el-table-column>
        <el-table-column prop="views" label="浏览量" width="90" sortable />
        <el-table-column prop="likes" label="点赞数" width="90" sortable />
        <el-table-column label="发布时间" width="120">
          <template #default="{ row }">{{ formatDate(row.publishTime) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button link type="primary" @click="$router.push(`/edit/${row.id}`)">编辑</el-button>
            <el-button link type="danger" @click="remove(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-pagination layout="prev, pager, next" :total="filteredWorks.length" :page-size="10" v-model:current-page="page" />
    </div>
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { ElMessageBox, ElMessage } from 'element-plus'
import BackendMenu from '../../components/BackendMenu.vue'
import { useWorkStore } from '../../stores/workStore'
import { useUserStore } from '../../stores/userStore'
import { useCategoryStore } from '../../stores/categoryStore'
import { formatDate } from '../../utils/date'

const workStore = useWorkStore()
const userStore = useUserStore()
const categoryStore = useCategoryStore()
const keyword = ref('')
const categoryId = ref('')
const status = ref('')
const sortKey = ref('updateTime')
const page = ref(1)

const filteredWorks = computed(() => workStore.worksByAuthor(userStore.currentUserId)
  .filter(work => !keyword.value || work.title.includes(keyword.value))
  .filter(work => !categoryId.value || work.categoryId === categoryId.value)
  .filter(work => !status.value || work.status === status.value)
  .sort((a, b) => b[sortKey.value] - a[sortKey.value]))
const pagedWorks = computed(() => filteredWorks.value.slice((page.value - 1) * 10, page.value * 10))

async function remove(id) {
  await ElMessageBox.confirm('确定删除该作品吗？', '提示')
  await workStore.deleteWork(id)
  ElMessage.success('已删除')
}
</script>

<style scoped>
.filters {
  display: grid;
  grid-template-columns: minmax(180px, 1fr) 150px 150px 150px;
  gap: 12px;
  margin-bottom: 16px;
}
.thumb {
  width: 62px;
  height: 46px;
  object-fit: cover;
  border-radius: 4px;
  background: #111;
}
.table { margin-bottom: 12px; }
@media (max-width: 860px) { .filters { grid-template-columns: 1fr; } }
</style>

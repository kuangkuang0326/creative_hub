<template>
  <section class="container backend-shell">
    <BackendMenu />
    <div>
      <div class="page-title">
        <h1>{{ mode === 'edit' ? '编辑作品' : '上传作品' }}</h1>
      </div>
      <el-form class="panel" label-position="top">
        <el-form-item label="作品标题">
          <el-input v-model.trim="form.title" maxlength="50" show-word-limit />
        </el-form-item>
        <el-form-item label="作品描述">
          <el-input v-model.trim="form.description" type="textarea" :rows="5" maxlength="500" show-word-limit />
        </el-form-item>
        <div class="form-grid">
          <el-form-item label="分类选择">
            <el-select v-model="form.categoryId" placeholder="请选择分类">
              <el-option v-for="category in categoryStore.categories" :key="category.id" :label="category.name" :value="category.id" />
            </el-select>
          </el-form-item>
          <el-form-item label="使用工具">
            <el-select v-model="form.toolsUsed" multiple placeholder="选择工具">
              <el-option v-for="tool in tools" :key="tool" :label="tool" :value="tool" />
            </el-select>
          </el-form-item>
        </div>
        <el-form-item label="标签">
          <el-select v-model="form.tags" multiple filterable allow-create default-first-option placeholder="最多 5 个标签">
            <el-option v-for="tag in popularTags" :key="tag.name" :label="tag.name" :value="tag.name" />
          </el-select>
        </el-form-item>
        <el-form-item label="图片上传">
          <input type="file" accept="image/*" multiple @change="handleFiles" />
          <p class="subtle">支持 1-9 张图片，单张小于 10MB，上传至阿里云 OSS。</p>
          <div class="preview-grid">
            <div v-for="(image, index) in form.images" :key="image" class="preview">
              <img :src="image" :style="previewStyle(index)" alt="预览" />
              <button type="button" @click="removeImage(index)">删除</button>
            </div>
          </div>
        </el-form-item>
        <el-form-item label="视频上传">
          <input type="file" accept="video/*" multiple @change="handleVideoFiles" />
          <p class="subtle">支持上传视频到阿里云 OSS，单个视频小于 500MB。</p>
          <div class="preview-grid">
            <div v-for="(video, index) in form.videos" :key="video.url || video" class="preview">
              <video :src="videoUrl(video)" :style="videoPreviewStyle(index)" controls muted playsinline preload="metadata"></video>
              <button type="button" @click="removeVideo(index)">删除</button>
            </div>
          </div>
        </el-form-item>
        <div class="actions">
          <button type="button" class="btn ghost" @click="save('draft')">保存草稿</button>
          <button type="button" class="btn secondary" @click="save('published')">立即发布</button>
          <RouterLink class="btn ghost" to="/manage/works">取消</RouterLink>
        </div>
      </el-form>
    </div>
  </section>
</template>

<script setup>
import { computed, reactive, watchEffect } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import BackendMenu from '../../components/BackendMenu.vue'
import { useWorkStore } from '../../stores/workStore'
import { useCategoryStore } from '../../stores/categoryStore'
import { validateWork } from '../../utils/validate'

const props = defineProps({
  mode: { type: String, default: 'create' }
})

const route = useRoute()
const router = useRouter()
const workStore = useWorkStore()
const categoryStore = useCategoryStore()
const tools = ['Photoshop','相机', 'Illustrator', 'Figma', 'After Effects', 'Premiere', 'Blender', 'Procreate', 'Lightroom']
const form = reactive({
  title: '',
  description: '',
  categoryId: '',
  tags: [],
  toolsUsed: [],
  images: [],
  imageMetas: [],
  videos: [],
  videoMetas: [],
  status: 'draft'
})

const popularTags = computed(() => categoryStore.tagsByWorks(workStore.publishedWorks))

watchEffect(() => {
  if (props.mode === 'edit') {
    const work = workStore.workById(route.params.id)
    if (work) {
      const draft = JSON.parse(JSON.stringify(work))
      Object.assign(form, {
        ...draft,
        images: draft.images || [],
        imageMetas: draft.imageMetas || [],
        videos: draft.videos || [],
        videoMetas: draft.videoMetas || []
      })
    }
  }
})

function getImageMeta(file) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file)
    const image = new Image()
    image.onload = () => {
      const width = image.naturalWidth || 1
      const height = image.naturalHeight || 1
      URL.revokeObjectURL(url)
      resolve({
        width,
        height,
        ratio: `${width} / ${height}`,
        ratioValue: width / height
      })
    }
    image.onerror = () => {
      URL.revokeObjectURL(url)
      reject(new Error('读取图片信息失败'))
    }
    image.src = url
  })
}

function getVideoMeta(file) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file)
    const video = document.createElement('video')
    video.preload = 'metadata'
    video.onloadedmetadata = () => {
      const width = video.videoWidth || 1
      const height = video.videoHeight || 1
      URL.revokeObjectURL(url)
      resolve({
        width,
        height,
        duration: Number(video.duration || 0),
        ratio: `${width} / ${height}`,
        ratioValue: width / height
      })
    }
    video.onerror = () => {
      URL.revokeObjectURL(url)
      reject(new Error('读取视频信息失败'))
    }
    video.src = url
  })
}

function uploadApiBase() {
  const configured = import.meta.env.VITE_UPLOAD_API_BASE_URL
  if (configured) return configured.replace(/\/$/, '')
  return ''
}

async function uploadVideo(file) {
  const data = new FormData()
  data.append('video', file)
  const response = await fetch(`${uploadApiBase()}/api/upload/video`, {
    method: 'POST',
    body: data
  })
  const result = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(result.message || '视频上传失败')
  return result
}

async function uploadImage(file) {
  const data = new FormData()
  data.append('image', file)
  const response = await fetch(`${uploadApiBase()}/api/upload/image`, {
    method: 'POST',
    body: data
  })
  const result = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(result.message || '图片上传失败')
  return result
}

async function handleFiles(event) {
  const files = [...event.target.files].slice(0, 9 - form.images.length)
  for (const file of files) {
    if (file.size > 10 * 1024 * 1024) {
      ElMessage.warning(`${file.name} 超过 10MB`)
      continue
    }
    try {
      const meta = await getImageMeta(file)
      const uploaded = await uploadImage(file)
      form.images.push(uploaded.url)
      form.imageMetas.push({ ...meta, src: uploaded.url })
    } catch (error) {
      ElMessage.error(error.message)
    }
  }
  event.target.value = ''
}

async function handleVideoFiles(event) {
  const files = [...event.target.files].slice(0, 3 - form.videos.length)
  for (const file of files) {
    if (file.size > 500 * 1024 * 1024) {
      ElMessage.warning(`${file.name} 超过 500MB`)
      continue
    }
    try {
      const meta = await getVideoMeta(file)
      const uploaded = await uploadVideo(file)
      const video = {
        url: uploaded.url,
        key: uploaded.key,
        name: uploaded.name || file.name,
        size: uploaded.size || file.size,
        mimeType: uploaded.mimeType || file.type
      }
      form.videos.push(video)
      form.videoMetas.push({ ...meta, src: video.url })
      ElMessage.success(`${file.name} 上传成功`)
    } catch (error) {
      ElMessage.error(error.message)
    }
  }
  event.target.value = ''
}

function removeImage(index) {
  form.images.splice(index, 1)
  form.imageMetas.splice(index, 1)
}

function removeVideo(index) {
  form.videos.splice(index, 1)
  form.videoMetas.splice(index, 1)
}

function previewStyle(index) {
  const ratio = form.imageMetas[index]?.ratio
  return ratio ? { aspectRatio: ratio } : {}
}

function videoPreviewStyle(index) {
  const ratio = form.videoMetas[index]?.ratio
  return ratio ? { aspectRatio: ratio } : {}
}

function videoUrl(video) {
  return typeof video === 'string' ? video : video?.url
}

async function save(status) {
  try {
    const coverMeta = form.imageMetas[0] || form.videoMetas[0]
    const payload = {
      ...form,
      status,
      tags: form.tags.slice(0, 5),
      coverRatio: coverMeta?.ratio,
      coverRatioValue: coverMeta?.ratioValue
    }
    const message = validateWork(payload)
    if (message) throw new Error(message)
    if (props.mode === 'edit') await workStore.updateWork(route.params.id, payload)
    else await workStore.createWork(payload)
    ElMessage.success(status === 'draft' ? '草稿已保存' : '作品已发布')
    router.push(status === 'draft' ? '/drafts' : '/manage/works')
  } catch (error) {
    ElMessage.error(error.message)
  }
}
</script>

<style scoped>
.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.preview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
  gap: 10px;
  width: 100%;
}
.preview {
  position: relative;
}
.preview img {
  display: block;
  width: 100%;
  height: auto;
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
}
.preview video {
  display: block;
  width: 100%;
  height: auto;
  border: 1.5px solid var(--ink);
  border-radius: var(--radius-sm);
  background: #111;
}
.preview button {
  position: absolute;
  right: 6px;
  top: 6px;
  border: 0;
  border-radius: var(--radius-sm);
  background: var(--accent);
  color: #fff;
  font-family: var(--font-mono);
  font-size: 11px;
  padding: 4px 9px;
}
.actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
@media (max-width: 760px) { .form-grid { grid-template-columns: 1fr; } }
</style>

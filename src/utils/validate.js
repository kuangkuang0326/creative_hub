export const emailReg = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

export function validateWork(work) {
  if (!work.title || work.title.length < 3 || work.title.length > 50) return '标题长度为 3-50 个字符'
  if (!work.description || work.description.length < 10 || work.description.length > 500) return '描述长度为 10-500 个字符'
  if (!work.categoryId) return '请选择分类'
  if (!work.images?.length && !work.videos?.length) return '请至少上传一张图片或一个视频'
  if ((work.images || []).length > 9) return '图片最多上传 9 张'
  if ((work.videos || []).length > 3) return '视频最多上传 3 个'
  if ((work.tags || []).length > 5) return '标签最多 5 个'
  return ''
}

export function debounce(fn, delay = 300) {
  let timer = null
  return (...args) => {
    clearTimeout(timer)
    timer = setTimeout(() => fn(...args), delay)
  }
}

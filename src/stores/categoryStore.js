import { defineStore } from 'pinia'
import { seedAll } from '../mock'

export const useCategoryStore = defineStore('category', {
  state: () => ({
    categories: seedAll().categories
  }),
  getters: {
    categoryById: state => id => state.categories.find(item => item.id === Number(id)),
    tagsByWorks: () => works => {
      const map = new Map()
      works.forEach(work => work.tags.forEach(tag => map.set(tag, (map.get(tag) || 0) + 1)))
      return [...map.entries()].map(([name, count]) => ({ name, count })).sort((a, b) => b.count - a.count)
    }
  },
  actions: {
    refreshCounts(works) {
      this.categories = this.categories.map(category => ({
        ...category,
        worksCount: works.filter(work => work.categoryId === category.id && work.status === 'published').length
      }))
    }
  },
  persist: true
})

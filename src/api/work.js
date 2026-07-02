import request from './request'

export const workApi = {
  list: () => request.get('/works'),
  detail: id => request.get(`/works/${id}`),
  create: data => request.post('/works', data),
  update: (id, data) => request.put(`/works/${id}`, data),
  remove: id => request.delete(`/works/${id}`)
}

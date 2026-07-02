import request from './request'

export const userApi = {
  login: data => request.post('/login', data),
  register: data => request.post('/register', data),
  profile: id => request.get(`/users/${id}`)
}

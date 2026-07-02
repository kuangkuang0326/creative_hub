import request from './request'

export const interactionApi = {
  like: workId => request.post(`/works/${workId}/like`),
  collect: workId => request.post(`/works/${workId}/collect`),
  comment: (workId, data) => request.post(`/works/${workId}/comments`, data),
  follow: userId => request.post(`/users/${userId}/follow`)
}

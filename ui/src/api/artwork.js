import request from '@/utils/request'

export function getArtworks(params) {
  return request.get('/artworks/', { params })
}

export function getArtwork(id) {
  return request.get('/artworks/' + id + '/')
}

export function getCategories() {
  return request.get('/categories/')
}

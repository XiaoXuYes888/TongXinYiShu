import request from '@/utils/request'

export function getCourses(params) {
  return request.get('/courses/list/', { params })
}

export function getCourseDetail(id) {
  return request.get('/courses/list/' + id + '/')
}

export function getTeachers(params) {
  return request.get('/courses/teachers/', { params })
}

export function createEnrollment(data) {
  return request.post('/courses/enrollment/create/', data)
}

export function getMyEnrollments() {
  return request.get('/courses/enrollment/my/')
}

export function getReviews(params) {
  return request.get('/courses/reviews/', { params })
}

export function createReview(data) {
  return request.post('/courses/reviews/create/', data)
}

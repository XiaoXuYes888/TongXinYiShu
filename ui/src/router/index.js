import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    component: () => import('@/components/layout/MainLayout.vue'),
    children: [
      { path: '', name: 'Home', component: () => import('@/views/Home.vue'), meta: { title: '首页' } },
      { path: 'about', name: 'About', component: () => import('@/views/About.vue'), meta: { title: '机构简介' } },
      { path: 'teachers', name: 'Teachers', component: () => import('@/views/Teachers.vue'), meta: { title: '师资力量' } },
      { path: 'gallery', name: 'Gallery', component: () => import('@/views/Gallery.vue'), meta: { title: '作品展示' } },
      { path: 'artwork/:id', name: 'ArtworkDetail', component: () => import('@/views/ArtworkDetail.vue'), meta: { title: '作品详情' } },
      { path: 'courses', name: 'Courses', component: () => import('@/views/Courses.vue'), meta: { title: '课程报名' } },
      { path: 'course/:id', name: 'CourseDetail', component: () => import('@/views/CourseDetail.vue'), meta: { title: '课程详情' } },
      { path: 'profile', name: 'Profile', component: () => import('@/views/Profile.vue'), meta: { title: '个人信息' } },
      { path: 'change-password', name: 'ChangePassword', component: () => import('@/views/ChangePassword.vue'), meta: { title: '修改密码' } },
      { path: 'my-courses', name: 'MyCourses', component: () => import('@/views/MyCourses.vue'), meta: { title: '我的课程' } },
      { path: 'join', name: 'Join', component: () => import('@/views/Join.vue'), meta: { title: '加入我们' } },
      { path: 'feedback', name: 'Feedback', component: () => import('@/views/Feedback.vue'), meta: { title: '意见反馈' } },
      { path: 'vip', name: 'Vip', component: () => import('@/views/Vip.vue'), meta: { title: 'VIP会员' } },
    ],
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录' },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/Register.vue'),
    meta: { title: '注册' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    return { top: 0 }
  },
})

router.beforeEach((to, from, next) => {
  const title = to.meta.title || '童心艺术殿'
  document.title = title + ' - 童心艺术殿'
  next()
})

export default router

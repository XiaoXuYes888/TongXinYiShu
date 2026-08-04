<template>
  <div class="home">
    <!-- Hero Carousel（来自站点配置：后台维护轮播图） -->
    <section class="hero-carousel">
      <div class="hero-top-fade"></div>
      <el-carousel height="100vh" :interval="6000" indicator-position="outside" arrow="hover">
        <el-carousel-item v-for="(slide, idx) in carouselSlides" :key="idx">
          <div class="slide" :style="{ backgroundImage: 'url(' + slide.img + ')' }">
            <div class="slide-overlay"></div>
            <div class="slide-content">
              <span class="slide-tag" v-if="slide.tag">{{ slide.tag }}</span>
              <h1>{{ slide.title }}</h1>
              <p>{{ slide.desc }}</p>
              <div class="slide-actions">
                <el-button type="primary" size="large" round @click="router.push(slide.link)">{{ slide.btn }}</el-button>
              </div>
            </div>
          </div>
        </el-carousel-item>
      </el-carousel>
      <div class="scroll-hint"><span class="scroll-arrow"></span></div>
    </section>

    <!-- Stats（来自站点配置：后台维护统计数字） -->
    <section class="stats-bar">
      <div class="stats-inner">
        <div class="stat-item" v-for="(stat, idx) in stats" :key="idx">
          <div class="stat-num">{{ stat.number }}</div>
          <div class="stat-label">{{ statLabel(stat) }}</div>
        </div>
      </div>
    </section>

    <!-- Hot Courses -->
    <section class="fullscreen-section courses-fs" ref="courseSection">
      <div class="fs-bg" :style="{ backgroundImage: 'url(' + siteStore.asset('bg.hero.art') + ')' }"></div>
      <div class="fs-overlay"></div>
      <div class="fs-content" :class="{ visible: courseVisible }">
        <h2>{{ t('hotCourses') }}</h2>
        <p class="fs-desc">{{ t('hotCoursesDesc') }}</p>
        <div class="fs-grid" v-loading="courseLoading">
          <div v-for="course in hotCourses" :key="course.id" class="fs-card" @click="router.push('/course/' + course.id)">
            <div class="fs-card-img" :style="{ backgroundImage: 'url(' + courseImages[course.category] + ')' }">
              <div class="fs-card-badge" v-if="course.is_featured">{{ t('recommended') }}</div>
            </div>
            <div class="fs-card-body">
              <div class="fs-card-tags">
                <span class="tag">{{ course.category_display }}</span>
                <span class="tag">{{ course.level_display }}</span>
                <span class="tag">{{ course.age_group_display }}</span>
              </div>
              <h4>{{ course.name }}</h4>
              <p class="fs-card-teacher">{{ course.teacher_name || t('pending') }}</p>
              <div class="fs-card-bottom">
                <span class="fs-price">{{ t('yuan', { n: course.price }) }}</span>
                <span class="fs-spots" v-if="course.spots_left > 0">{{ t("spotsLeft", { n: course.spots_left }) }}</span>
                <span class="fs-spots full" v-else>{{ t('full') }}</span>
              </div>
            </div>
          </div>
        </div>
        <el-button class="fs-btn" size="large" round @click="router.push('/courses')">{{ t('viewAllCourses') }}</el-button>
      </div>
    </section>

    <!-- Teacher Section -->
    <section class="fullscreen-section teacher-fs" ref="teacherSection">
      <div class="fs-bg" :style="{ backgroundImage: 'url(' + siteStore.asset('bg.section.art') + ')' }"></div>
      <div class="fs-overlay"></div>
      <div class="fs-content" :class="{ visible: teacherVisible }">
        <h2>{{ t('teacherTeam') }}</h2>
        <p class="fs-desc">{{ t('teacherTeamDesc') }}</p>
        <div class="fs-teacher-grid">
          <div v-for="teacher in teachers" :key="teacher.id" class="fs-teacher-card" @click="router.push('/teachers')">
            <div class="fs-teacher-photo" :style="{ backgroundImage: 'url(' + teacher.photo + ')' }"></div>
            <div class="fs-teacher-info">
              <h3>{{ teacher.name }}</h3>
              <p class="fs-teacher-title">{{ teacher.title }}</p>
              <p class="fs-teacher-bio">{{ teacher.bio }}</p>
              <div class="fs-teacher-tags">
                <span class="tag" v-for="tag in teacher.tags" :key="tag">{{ tag }}</span>
              </div>
            </div>
          </div>
        </div>
        <el-button class="fs-btn" size="large" round @click="router.push('/teachers')">{{ t('learnMoreTeachers') }}</el-button>
      </div>
    </section>

    <!-- Parent Reviews -->
    <section class="section review-section">
      <div class="review-bg">
        <div class="review-bg-img" :style="{ backgroundImage: 'url(' + siteStore.asset('bg.hero.art') + ')' }"></div>
        <div class="review-bg-overlay"></div>
      </div>
      <div class="section-inner">
        <h2 class="section-title">{{ t('parentSays') }}</h2>
        <p class="section-desc">{{ t('parentSaysDesc') }}</p>
        <div class="review-carousel-wrapper">
          <div class="review-cards-track" ref="reviewTrackRef" @mouseenter="pauseReviewAutoPlay" @mouseleave="startReviewAutoPlay">
            <div v-for="(review, idx) in reviewCardsDoubled" :key="idx" class="review-card">
              <div class="review-card-top">
                <div class="review-quote"></div>
                <div class="review-rating">
                  <span v-for="s in 5" :key="s" class="review-star" :class="{ filled: s <= review.rating }">★</span>
                </div>
              </div>
              <p class="review-text">{{ review.content }}</p>
              <div class="review-card-bottom">
                <div class="review-avatar" :style="{ background: avatarColors[idx % avatarColors.length] }">
                  <span>{{ review.parent_name ? review.parent_name.charAt(0) : '?' }}</span>
                </div>
                <div class="review-user-info">
                  <span class="review-name">{{ review.parent_name }}</span>
                  <span class="review-child" v-if="review.child_name">{{ review.child_name }} {{ t('reviewChildSuffix') }}</span>
                </div>
                <span class="review-verified" v-if="review.rating >= 4">✓</span>
              </div>
            </div>
          </div>
        </div>
        <div class="review-stats-bar">
          <div class="review-stat-item">
            <span class="review-stat-num">4.9</span>
            <span class="review-stat-stars">★★★★★</span>
            <span class="review-stat-label">{{ t('reviewAvgScore') }}</span>
          </div>
          <div class="review-stat-divider"></div>
          <div class="review-stat-item">
            <span class="review-stat-num">98%</span>
            <span class="review-stat-label">{{ t('reviewRecommend') }}</span>
          </div>
          <div class="review-stat-divider"></div>
          <div class="review-stat-item">
            <span class="review-stat-num">1000+</span>
            <span class="review-stat-label">{{ t('reviewTotalCount') }}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta-section">
      <div class="cta-overlay"></div>
      <div class="cta-content">
        <h2>{{ t('ctaTitle') }}</h2>
        <p>{{ t('ctaDesc') }}</p>
        <div class="cta-actions">
          <el-button type="primary" size="large" round @click="router.push('/courses')">{{ t('ctaBtn1') }}</el-button>
          <el-button size="large" round plain @click="router.push('/feedback')">{{ t('ctaBtn2') }}</el-button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useLangStore } from '@/store/lang'
import { useSiteStore } from '@/store/site'
import request from '@/utils/request'
import { getCourses, getReviews } from '@/api/course'
import { getBanners, getSiteStats } from '@/api/site'

const router = useRouter()
const langStore = useLangStore()
const siteStore = useSiteStore()
const { t } = langStore

const courseLoading = ref(false)
const hotCourses = ref([])
const reviews = ref([])
const banners = ref([])
const stats = ref([])

// 评价兜底（接口无数据时展示）
const defaultReviews = computed(() => langStore.lang === 'zh' ? [
  { parent_name: '小明妈妈', child_name: '小明', content: '孩子在这里学了半年绘画，从不会拿笔到自己创作完整的画，进步非常大！老师特别有耐心。', rating: 5 },
  { parent_name: '乐乐爸', child_name: '乐乐', content: '课程内容很丰富，每次都有新的主题和材料。孩子每周都特别期待来上课，回家还会主动画画！', rating: 5 },
  { parent_name: '小花妈妈', child_name: '小花', content: '环境很好，教室宽敞明亮，画材都是安全环保的。老师会根据每个孩子的特点来引导，非常专业！', rating: 5 },
  { parent_name: '果果妈妈', child_name: '果果', content: '女儿以前很内向，来了以后变得开朗了很多。通过画画表达自己的想法，还交到了好多好朋友。', rating: 5 },
  { parent_name: '轩轩爸爸', child_name: '轩轩', content: '小班教学真的很好，老师能关注到每个孩子。轩轩的专注力和观察力都提升了很多。', rating: 5 },
  { parent_name: '瑾瑾妈妈', child_name: '瑾瑾', content: '孩子特别喜欢这里的书法课，老师教得很细致。现在瑾瑾的字体越来越好看了。', rating: 4 },
] : [
  { parent_name: 'Sarah M.', child_name: 'Emma', content: 'My daughter has been taking painting classes here for 6 months. The progress is amazing! Teachers are incredibly patient.', rating: 5 },
  { parent_name: 'David L.', child_name: 'Lucas', content: 'Rich curriculum with new themes every class. Lucas looks forward to art class every week!', rating: 5 },
  { parent_name: 'Emily W.', child_name: 'Sophie', content: 'Great environment with spacious classrooms and safe materials. Professional teachers!', rating: 5 },
  { parent_name: 'Jessica K.', child_name: 'Olivia', content: 'My daughter used to be shy but has become much more outgoing through art.', rating: 5 },
  { parent_name: 'Michael R.', child_name: 'Ethan', content: 'Small class sizes mean teachers focus on each child. Ethan\'s creativity has improved significantly.', rating: 5 },
  { parent_name: 'Lisa T.', child_name: 'Chloe', content: 'Chloe loves the calligraphy class! Her handwriting has improved so much.', rating: 4 },
])

const reviewCardsDoubled = computed(() => {
  const source = reviews.value.length > 0 ? reviews.value : defaultReviews.value
  return [...source, ...source]
})

// 统计 label 按语言取
function statLabel(stat) {
  return langStore.lang === 'zh' ? stat.label : (stat.label_en || stat.label)
}

// 轮播图：优先用后台 banners，无数据时用兜底
const carouselSlides = computed(() => {
  if (banners.value.length > 0) {
    return banners.value.map((b, i) => ({
      tag: '',
      title: b.title || t('slideTitle' + (i + 1)),
      desc: b.subtitle || t('slideDesc' + (i + 1)),
      btn: t('slideBtn' + (i + 1)) || t('slideBtn1'),
      link: b.link || '/courses',
      img: b.image_url_resolved,
    }))
  }
  return [
    { tag: t('slideTag1'), title: t('slideTitle1'), desc: t('slideDesc1'), btn: t('slideBtn1'), link: '/courses', img: siteStore.asset('bg.hero.purple') },
    { tag: t('slideTag2'), title: t('slideTitle2'), desc: t('slideDesc2'), btn: t('slideBtn2'), link: '/courses', img: siteStore.asset('bg.hero.art') },
    { tag: t('slideTag3'), title: t('slideTitle3'), desc: t('slideDesc3'), btn: t('slideBtn3'), link: '/gallery', img: siteStore.asset('bg.hero.gallery') },
    { tag: t('slideTag4'), title: t('slideTitle4'), desc: t('slideDesc4'), btn: t('slideBtn4'), link: '/register', img: siteStore.asset('bg.section.art') },
  ]
})

const avatarColors = [
  'linear-gradient(135deg, #ff9a9e, #fad0c4)',
  'linear-gradient(135deg, #a18cd1, #fbc2eb)',
  'linear-gradient(135deg, #fbc2eb, #a6c1ee)',
  'linear-gradient(135deg, #84fab0, #8fd3f4)',
  'linear-gradient(135deg, #fccb90, #d57eeb)',
  'linear-gradient(135deg, #e0c3fc, #8ec5fc)',
  'linear-gradient(135deg, #f093fb, #f5576c)',
  'linear-gradient(135deg, #5ee7df, #b490ca)',
  'linear-gradient(135deg, #c3cfe2, #f5f7fa)',
  'linear-gradient(135deg, #667eea, #764ba2)',
]

const reviewTrackRef = ref(null)
let reviewAutoPlayTimer = null
let reviewScrollPos = 0

function pauseReviewAutoPlay() {
  if (reviewAutoPlayTimer) clearInterval(reviewAutoPlayTimer)
}
function startReviewAutoPlay() {
  pauseReviewAutoPlay()
  reviewAutoPlayTimer = setInterval(() => {
    if (!reviewTrackRef.value) return
    reviewScrollPos += 1
    const maxScroll = reviewTrackRef.value.scrollWidth / 2
    if (reviewScrollPos >= maxScroll) reviewScrollPos = 0
    reviewTrackRef.value.style.transform = 'translateX(-' + reviewScrollPos + 'px)'
  }, 30)
}

const courseSection = ref(null)
const teacherSection = ref(null)
const courseVisible = ref(false)
const teacherVisible = ref(false)

const courseImages = {
  painting: siteStore.asset('bg.hero.art'),
  handcraft: siteStore.asset('bg.hero.gallery'),
  calligraphy: 'https://images.unsplash.com/photo-1455390582262-044cdead277a?w=600&q=80',
  clay: 'https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=600&q=80',
  creative: siteStore.asset('bg.hero.gallery'),
  sketch: siteStore.asset('bg.hero.art'),
}

const teachers = ref([])
const teacherPhotos = [
  'https://images.unsplash.com/photo-1580894894513-541e068a3e2b?w=400&q=80',
  'https://images.unsplash.com/photo-1544717305-2782549b5136?w=400&q=80',
  'https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=400&q=80',
  'https://images.unsplash.com/photo-1577896851231-70ef18881754?w=400&q=80',
]

async function fetchTeachers() {
  try {
    const data = await request.get('/courses/teachers/')
    const list = data.results || data
    teachers.value = list.filter(t => t.show_on_home).map((t, i) => ({
      ...t,
      photo: t.avatar || teacherPhotos[i % teacherPhotos.length],
      tags: t.specialties_list || [],
    }))
  } catch (e) {
    console.error('Failed to load teachers:', e)
  }
}

let observer = null
function setupObserver() {
  observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        if (entry.target === courseSection.value) courseVisible.value = true
        if (entry.target === teacherSection.value) teacherVisible.value = true
      }
    })
  }, { threshold: 0.15 })
  if (courseSection.value) observer.observe(courseSection.value)
  if (teacherSection.value) observer.observe(teacherSection.value)
}

onMounted(async () => {
  setupObserver()
  courseLoading.value = true
  try {
    const [courseRes, reviewRes, bannerRes, statRes] = await Promise.all([
      getCourses({ page_size: 8 }),
      getReviews({ page_size: 10 }),
      getBanners(),
      getSiteStats(),
    ])
    hotCourses.value = (courseRes.results || courseRes).slice(0, 8)
    reviews.value = reviewRes.results || reviewRes
    banners.value = bannerRes.results || bannerRes || []
    stats.value = statRes || []
  } catch (e) { /* ignore */ }
  finally { courseLoading.value = false }
  fetchTeachers()
  startReviewAutoPlay()
})

onUnmounted(() => {
  if (observer) observer.disconnect()
  pauseReviewAutoPlay()
})
</script>

<style scoped>/* Hero Carousel */.hero-carousel { position: relative; }.hero-top-fade {  position: absolute; top: 0; left: 0; right: 0; height: 120px; z-index: 5;  background: linear-gradient(to bottom, rgba(0,0,0,0.45) 0%, transparent 100%);  pointer-events: none;}.hero-carousel :deep(.el-carousel) { height: 100vh; }.hero-carousel :deep(.el-carousel__container) { height: 100%; }.hero-carousel :deep(.el-carousel__indicator.el-carousel__button) {  width: 40px; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.5);}.hero-carousel :deep(.el-carousel__indicator.is-active.el-carousel__button) {  background: #fff; width: 60px;}.slide {  height: 100%; background-size: cover; background-position: center;  display: flex; align-items: center; justify-content: center; position: relative;}.slide-overlay {  position: absolute; inset: 0;  background: linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0.15) 40%, rgba(0,0,0,0.4) 100%);}.slide-content {  position: relative; z-index: 1; text-align: center; color: #fff;  max-width: 800px; padding: 0 24px;}.slide-tag {  display: inline-block; background: rgba(255,255,255,0.2); backdrop-filter: blur(8px);  padding: 8px 24px; border-radius: 24px; font-size: 14px; margin-bottom: 20px; letter-spacing: 2px;}.slide-content h1 {  font-size: 52px; font-weight: 700; margin-bottom: 20px; line-height: 1.2;  text-shadow: 0 4px 20px rgba(0,0,0,0.3);}.slide-content p {  font-size: 18px; opacity: 0.9; margin-bottom: 36px; line-height: 1.8;  text-shadow: 0 2px 8px rgba(0,0,0,0.2);}.slide-actions.el-button--primary {  background: rgba(255,255,255,0.95); color: #333; border: none;  font-size: 18px; padding: 14px 48px; height: auto; font-weight: 600;  box-shadow: 0 4px 20px rgba(0,0,0,0.2);}.slide-actions.el-button--primary:hover { background: #fff; transform: translateY(-2px); }.scroll-hint { position: absolute; bottom: 40px; left: 50%; transform: translateX(-50%); z-index: 10; }.scroll-arrow {  display: block; width: 24px; height: 24px; border-right: 2px solid #fff; border-bottom: 2px solid #fff;  transform: rotate(45deg); animation: scrollBounce 2s infinite; opacity: 0.6;}@keyframes scrollBounce {  0%, 100% { transform: rotate(45deg) translateY(0); opacity: 0.6; }  50% { transform: rotate(45deg) translateY(10px); opacity: 1; }}/* Stats */.stats-bar { background: #fff; padding: 40px 24px; box-shadow: 0 2px 20px rgba(0,0,0,0.06); }.stats-inner { max-width: 1280px; margin: 0 auto; display: flex; justify-content: space-around; }.stat-item { text-align: center; }.stat-num { font-size: 36px; font-weight: 700; background: linear-gradient(135deg, #667eea, #764ba2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 4px; }.stat-label { font-size: 14px; color: #999; letter-spacing: 1px; }/* Fullscreen Sections */.fullscreen-section {  position: relative; min-height: 100vh;  display: flex; align-items: center; justify-content: center;  overflow: hidden;}.fs-bg {  position: absolute; inset: 0;  background-size: cover; background-position: center;  transform: scale(1.05);  transition: transform 8s ease;}.fullscreen-section:hover.fs-bg { transform: scale(1); }.fs-overlay {  position: absolute; inset: 0;  background: rgba(0,0,0,0.7);  backdrop-filter: blur(2px);}.fs-content {  position: relative; z-index: 1;  width: 100%; max-width: 1280px;  padding: 80px 32px;  text-align: center;  color: #fff;  opacity: 0;  transform: translateY(60px);  transition: opacity 0.8s ease, transform 0.8s ease;}.fs-content.visible {  opacity: 1;  transform: translateY(0);}.fs-content h2 {  font-size: 42px; font-weight: 300; margin-bottom: 12px;  letter-spacing: 3px;}.fs-desc {  font-size: 17px; opacity: 0.7; margin-bottom: 48px;}.fs-btn {  margin-top: 40px;  background: transparent !important;  color: #fff !important;  border: 1px solid rgba(255,255,255,0.4) !important;  font-size: 16px; padding: 12px 36px;}.fs-btn:hover {  background: rgba(255,255,255,0.15) !important;  border-color: rgba(255,255,255,0.8) !important;}/* Course Grid inside fullscreen */.fs-grid {  display: grid;  grid-template-columns: repeat(4, 1fr);  gap: 20px;  margin-top: 8px;}.fs-card {  background: rgba(255,255,255,0.1);  backdrop-filter: blur(10px);  border-radius: 14px; overflow: hidden;  cursor: pointer; transition: all 0.4s;  border: 1px solid rgba(255,255,255,0.08);}.fs-card:hover {  transform: translateY(-6px);  background: rgba(255,255,255,0.18);  box-shadow: 0 16px 40px rgba(0,0,0,0.3);}.fs-card-img {  height: 160px; background-size: cover; background-position: center;  position: relative;}.fs-card-badge {  position: absolute; top: 10px; left: 10px;  background: linear-gradient(135deg, #ff6b6b, #ee5a24);  color: #fff; padding: 3px 12px; border-radius: 10px; font-size: 11px;}.fs-card-body { padding: 16px; text-align: left; }.fs-card-tags { display: flex; gap: 6px; margin-bottom: 8px; flex-wrap: wrap; }.tag {  display: inline-block; padding: 2px 10px; border-radius: 10px;  font-size: 11px; background: rgba(255,255,255,0.15); color: rgba(255,255,255,0.8);}.fs-card-body h4 { font-size: 15px; margin-bottom: 6px; font-weight: 600; }.fs-card-teacher { font-size: 12px; opacity: 0.6; margin-bottom: 10px; }.fs-card-bottom { display: flex; justify-content: space-between; align-items: center; }.fs-price { font-size: 18px; font-weight: 700; color: #ff9a9e; }.fs-spots { font-size: 11px; opacity: 0.6; }.fs-spots.full { opacity: 0.4; }/* Teacher Grid inside fullscreen */.fs-teacher-grid {  display: grid;  grid-template-columns: repeat(4, 1fr);  gap: 24px;}.fs-teacher-card {  background: rgba(255,255,255,0.08);  backdrop-filter: blur(10px);  border-radius: 14px; overflow: hidden;  cursor: pointer; transition: all 0.4s;  border: 1px solid rgba(255,255,255,0.06);}.fs-teacher-card:hover {  transform: translateY(-6px);  background: rgba(255,255,255,0.15);  box-shadow: 0 16px 40px rgba(0,0,0,0.3);}.fs-teacher-photo {  height: 200px; background-size: cover; background-position: center top;}.fs-teacher-info { padding: 18px; text-align: left; }.fs-teacher-info h3 { font-size: 17px; margin-bottom: 4px; }.fs-teacher-title { font-size: 12px; color: #ff9a9e; margin-bottom: 8px; font-weight: 500; }.fs-teacher-bio {  font-size: 12px; opacity: 0.6; line-height: 1.6; margin-bottom: 10px;  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;}.fs-teacher-tags { display: flex; gap: 6px; }/* Parent Reviews */
.section { padding: 80px 24px; }
.section-inner { max-width: 1280px; margin: 0 auto; position: relative; z-index: 2; }
.section-title { text-align: center; font-size: 36px; color: #fff; margin-bottom: 12px; font-weight: 300; letter-spacing: 2px; }
.section-desc { text-align: center; color: rgba(255,255,255,0.7); font-size: 16px; margin-bottom: 48px; }
.review-section { position: relative; overflow: hidden; padding: 100px 24px 60px; min-height: 600px; }
.review-bg { position: absolute; inset: 0; z-index: 0; }
.review-bg-img { width: 100%; height: 100%; background-size: cover; background-position: center; }
.review-bg-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(102,126,234,0.92) 0%, rgba(118,75,162,0.92) 100%); }

.review-carousel-wrapper {
  overflow: hidden;
  margin-bottom: 40px;
  mask-image: linear-gradient(to right, transparent 0%, black 5%, black 95%, transparent 100%);
  -webkit-mask-image: linear-gradient(to right, transparent 0%, black 5%, black 95%, transparent 100%);
}
.review-cards-track {
  display: flex;
  gap: 20px;
  width: max-content;
  will-change: transform;
}
.review-card {
  width: 320px;
  flex-shrink: 0;
  background: rgba(255,255,255,0.12);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.18);
  border-radius: 16px;
  padding: 24px;
  color: #fff;
  transition: all 0.4s cubic-bezier(0.4,0,0.2,1);
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.review-card:hover {
  background: rgba(255,255,255,0.22);
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0,0,0,0.2);
}
.review-card-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}
.review-quote {
  font-size: 56px;
  line-height: 1;
  color: rgba(255,255,255,0.2);
  font-family: Georgia, serif;
}
.review-quote::before {
  content: '\201C';
}
.review-rating {
  display: flex;
  gap: 2px;
}
.review-star {
  font-size: 14px;
  color: rgba(255,255,255,0.3);
}
.review-star.filled {
  color: #ffc107;
  text-shadow: 0 0 6px rgba(255,193,7,0.4);
}
.review-text {
  font-size: 14px;
  line-height: 1.7;
  color: rgba(255,255,255,0.9);
  flex: 1;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.review-card-bottom {
  display: flex;
  align-items: center;
  gap: 10px;
  padding-top: 12px;
  border-top: 1px solid rgba(255,255,255,0.1);
}
.review-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 15px;
  font-weight: 700;
  color: #fff;
  flex-shrink: 0;
}
.review-user-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.review-name {
  font-size: 14px;
  font-weight: 600;
  color: #ffeaa7;
}
.review-child {
  font-size: 11px;
  color: rgba(255,255,255,0.5);
}
.review-verified {
  margin-left: auto;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #27ae60;
  color: #fff;
  font-size: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.review-stats-bar {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 32px;
  padding: 24px 32px;
  background: rgba(255,255,255,0.08);
  border-radius: 16px;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.1);
  max-width: 600px;
  margin: 0 auto;
}
.review-stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}
.review-stat-num {
  font-size: 28px;
  font-weight: 700;
  color: #fff;
}
.review-stat-stars {
  font-size: 14px;
  color: #ffc107;
  letter-spacing: 2px;
}
.review-stat-label {
  font-size: 12px;
  color: rgba(255,255,255,0.6);
}
.review-stat-divider {
  width: 1px;
  height: 40px;
  background: rgba(255,255,255,0.15);
}/* CTA */.cta-section {  position: relative; padding: 120px 32px; text-align: center;  background: url('https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?w=1920&q=80') center/cover;}.cta-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(102,126,234,0.85), rgba(118,75,162,0.85)); }.cta-content { position: relative; z-index: 1; max-width: 600px; margin: 0 auto; }.cta-content h2 { font-size: 36px; color: #fff; margin-bottom: 16px; font-weight: 300; }.cta-content p { font-size: 17px; color: rgba(255,255,255,0.85); margin-bottom: 36px; }.cta-actions { display: flex; justify-content: center; gap: 16px; flex-wrap: wrap; }.cta-actions.el-button--primary { background: #fff; color: #764ba2; border: none; font-size: 16px; padding: 14px 40px; height: auto; }.cta-actions.el-button--default { background: transparent; color: #fff; border-color: rgba(255,255,255,0.5); font-size: 16px; padding: 14px 40px; height: auto; }/* Responsive */@media (max-width: 1024px) {.fs-grid { grid-template-columns: repeat(2, 1fr); }.fs-teacher-grid { grid-template-columns: repeat(2, 1fr); }}@media (max-width: 768px) {.slide-content h1 { font-size: 28px; }.slide-content p { font-size: 15px; }.stats-inner { flex-wrap: wrap; gap: 24px; }.stat-item { width: 40%; }.fs-content h2 { font-size: 30px; }.fs-grid { grid-template-columns: 1fr; }.fs-teacher-grid { grid-template-columns: 1fr; }.review-card { width: 280px; }
.review-stats-bar { gap: 20px; padding: 20px 16px; }
.review-stat-num { font-size: 22px; }}</style>

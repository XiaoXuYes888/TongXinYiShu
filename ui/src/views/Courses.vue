<template>
  <div class="courses-page">
    <!-- Hero Section -->
    <section class="courses-hero">
      <div class="hero-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-purple)' }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('coursesTitle') }}</h1>
        <p>{{ t('coursesDesc') }}</p>
      </div>
    </section>

    <!-- Filter Bar -->
    <div class="filter-section">
      <div class="filter-inner">
        <div class="filter-group">
          <span class="filter-label">{{ t('category') }}：</span>
          <div class="filter-tabs">
            <span class="filter-tab" :class="{ active: !filters.category }" @click="filters.category = null; loadCourses()">{{ t('all') }}</span>
            <span class="filter-tab" :class="{ active: filters.category === c.value }" v-for="c in categories" :key="c.value" @click="filters.category = c.value; loadCourses()">{{ c.label }}</span>
          </div>
        </div>
        <div class="filter-group">
          <span class="filter-label">{{ t('level') }}：</span>
          <div class="filter-tabs">
            <span class="filter-tab" :class="{ active: !filters.level }" @click="filters.level = null; loadCourses()">{{ t('all') }}</span>
            <span class="filter-tab" :class="{ active: filters.level === l.value }" v-for="l in levels" :key="l.value" @click="filters.level = l.value; loadCourses()">{{ l.label }}</span>
          </div>
        </div>
        <div class="filter-group">
          <span class="filter-label">{{ t('age') }}：</span>
          <div class="filter-tabs">
            <span class="filter-tab" :class="{ active: !filters.age_group }" @click="filters.age_group = null; loadCourses()">{{ t('all') }}</span>
            <span class="filter-tab" :class="{ active: filters.age_group === a.value }" v-for="a in ageGroups" :key="a.value" @click="filters.age_group = a.value; loadCourses()">{{ a.label }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Courses Grid -->
    <div class="courses-grid-section" v-loading="loading">
      <div class="courses-grid">
        <div v-for="course in courses" :key="course.id" class="course-card" @click="router.push('/course/' + course.id)">
          <div class="course-badge" v-if="course.is_featured">⭐ {{ t('recommended') }}</div>
          <div class="course-badge badge-hot" v-if="course.enrollment_status === 'hot' && !course.is_featured">🔥 {{ t('hotEnrollment') }}</div>
          <div class="course-badge badge-full" v-if="course.enrollment_status === 'full'">🚫 {{ t('fullyBooked') }}</div>
          <div class="course-cover">
            <span>🎨</span>
          </div>
          <div class="course-body">
            <div class="course-tags">
              <span class="tag tag-danger">{{ course.category_display }}</span>
              <span class="tag">{{ course.level_display }}</span>
              <span class="tag">{{ course.age_group_display }}</span>
            </div>
            <h4>{{ course.name }}</h4>
            <p class="course-teacher">👩‍🏫 {{ course.teacher_name || t('pending') }}</p>
            <p class="course-schedule">📅 {{ course.schedule }} · {{ course.duration }}</p>
            <div class="course-goals" v-if="course.goals_list && course.goals_list.length">
              <span v-for="g in course.goals_list.slice(0, 2)" :key="g" class="goal-tag">✓ {{ g }}</span>
            </div>
            <div class="course-footer">
              <div class="course-price">
                <span class="price">{{ t('yuan', { n: course.price }) }}</span>
                <span class="original-price" v-if="course.original_price > course.price">{{ t('yuan', { n: course.original_price }) }}</span>
              </div>
            <div class="enrollment-info">
              <div class="enrollment-bar">
                <div class="enrollment-fill" :class="{ 'full': course.current_students >= course.max_students, 'hot': course.enrollment_status === 'hot' }" :style="{ width: Math.min(100, (course.current_students / course.max_students) * 100) + '%' }"></div>
              </div>
              <span class="enrollment-text">{{ course.current_students }}/{{ course.max_students }} {{ t('enrollmentProgress') }}</span>
            </div>
            </div>
          </div>
        </div>
      </div>

      <el-empty v-if="!loading && courses.length === 0" :description="t('noCourses')" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getCourses } from '@/api/course'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const loading = ref(false)
const courses = ref([])

const categories = computed(() => [
  { value: 'painting', label: t('catPainting') },
  { value: 'handcraft', label: t('catHandcraft') },
  { value: 'calligraphy', label: t('catCalligraphy') },
  { value: 'clay', label: t('catClay') },
  { value: 'creative', label: t('catCreative') },
  { value: 'sketch', label: t('catSketch') },
])

const levels = computed(() => [
  { value: 'basic', label: t('lvlBasic') },
  { value: 'intermediate', label: t('lvlIntermediate') },
  { value: 'advanced', label: t('lvlAdvanced') },
  { value: 'special', label: t('lvlSpecial') },
])

const ageGroups = computed(() => [
  { value: '3-5', label: '3-5' + t('yearsOld') },
  { value: '5-7', label: '5-7' + t('yearsOld') },
  { value: '7-9', label: '7-9' + t('yearsOld') },
  { value: '9-12', label: '9-12' + t('yearsOld') },
])

const filters = reactive({ category: null, level: null, age_group: null })

async function loadCourses() {
  loading.value = true
  try {
    const params = {}
    if (filters.category) params.category = filters.category
    if (filters.level) params.level = filters.level
    if (filters.age_group) params.age_group = filters.age_group
    const res = await getCourses(params)
    courses.value = res.results || res
  } finally {
    loading.value = false
  }
}

onMounted(() => loadCourses())
</script>

<style scoped>
.courses-page { background: #0d0d1a; }

.courses-hero {
  position: relative; height: 50vh; min-height: 350px; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
}
.hero-bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
}
.hero-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.85) 0%, rgba(118,75,162,0.85) 100%);
}
.hero-content {
  position: relative; z-index: 1; text-align: center; color: #fff;
}
.hero-content h1 {
  font-size: 48px; font-weight: 300; letter-spacing: 4px; margin-bottom: 16px;
}
.hero-content p {
  font-size: 18px; opacity: 0.85; letter-spacing: 2px; font-weight: 300;
}

/* Glass Filter Bar */
.filter-section {
  position: sticky; top: 64px; z-index: 50;
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255,255,255,0.1);
}
.filter-inner {
  max-width: 1280px; margin: 0 auto;
  padding: 14px 24px;
  display: flex; flex-direction: column; gap: 10px;
}
.filter-group { display: flex; align-items: center; gap: 8px; }
.filter-label {
  font-size: 13px; color: rgba(255,255,255,0.5); flex-shrink: 0; width: 48px;
}
.filter-tabs { display: flex; gap: 6px; flex-wrap: wrap; }
.filter-tab {
  padding: 6px 16px; border-radius: 20px; font-size: 13px;
  cursor: pointer; transition: all 0.3s;
  background: rgba(255,255,255,0.08);
  color: rgba(255,255,255,0.5);
  border: 1px solid rgba(255,255,255,0.08);
}
.filter-tab:hover {
  background: rgba(255,255,255,0.15);
  color: #fff;
}
.filter-tab.active {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: #fff; font-weight: 500;
  border-color: transparent;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

/* Courses Grid */
.courses-grid-section {
  max-width: 1280px; margin: 0 auto;
  padding: 40px 24px; min-height: 400px;
}
.courses-grid {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px;
}
.course-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 20px;
  overflow: hidden; cursor: pointer;
  transition: all 0.4s;
  position: relative;
}
.course-card:hover {
  transform: translateY(-8px);
  background: rgba(255,255,255,0.12);
  border-color: rgba(255,255,255,0.2);
  box-shadow: 0 16px 40px rgba(0,0,0,0.3);
}
.course-badge {
  position: absolute; top: 12px; right: 12px;
  background: linear-gradient(135deg, #ff6b6b, #ee5a24);
  color: #fff; padding: 4px 14px; border-radius: 12px;
  font-size: 12px; z-index: 1;
}
.course-cover {
  height: 140px;
  background: linear-gradient(135deg, rgba(102,126,234,0.3), rgba(118,75,162,0.3));
  display: flex; align-items: center; justify-content: center;
}
.course-cover span { font-size: 48px; }
.course-body { padding: 20px; }
.course-tags { display: flex; gap: 6px; margin-bottom: 10px; flex-wrap: wrap; }
.tag {
  display: inline-block; padding: 3px 12px; border-radius: 16px;
  font-size: 12px;
  background: rgba(255,255,255,0.1);
  color: rgba(255,255,255,0.7);
  border: 1px solid rgba(255,255,255,0.1);
}
.tag-danger {
  background: rgba(255,107,107,0.2);
  color: #ff9a9e;
  border-color: rgba(255,107,107,0.2);
}
.course-body h4 {
  font-size: 17px; color: #fff; margin-bottom: 8px;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.course-teacher, .course-schedule {
  font-size: 13px; color: rgba(255,255,255,0.5); margin-bottom: 4px;
}
.course-goals { margin: 10px 0; }
.goal-tag {
  display: inline-block; font-size: 12px; color: #8b9cf7; margin-right: 8px;
}
.course-footer {
  display: flex; justify-content: space-between; align-items: center;
  margin-top: 14px; padding-top: 14px;
  border-top: 1px solid rgba(255,255,255,0.08);
}
.price { font-size: 22px; font-weight: 700; color: #ff9a9e; }
.original-price {
  font-size: 13px; color: rgba(255,255,255,0.3);
  text-decoration: line-through; margin-left: 8px;
}
.spots-left { font-size: 12px; color: #ff9a9e; }
.spots-full { font-size: 12px; color: rgba(255,255,255,0.4); }

@media (max-width: 1024px) {
  .courses-grid { grid-template-columns: repeat(2, 1fr); }
}

.enrollment-info { width: 100%; }
.enrollment-bar { height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; overflow: hidden; margin-bottom: 6px; }
.enrollment-fill { height: 100%; background: linear-gradient(90deg, #67c23a, #95d475); border-radius: 3px; transition: width 0.6s ease; }
.enrollment-fill.hot { background: linear-gradient(90deg, #e6a23c, #f5c942); }
.enrollment-fill.full { background: linear-gradient(90deg, #f56c6c, #fab6b6); }
.enrollment-text { font-size: 12px; color: rgba(255,255,255,0.5); }
.badge-hot { background: linear-gradient(135deg, #e6a23c, #f5c942) !important; }
.badge-full { background: linear-gradient(135deg, #f56c6c, #c45656) !important; }
@media (max-width: 768px) {
  .courses-hero { height: 35vh; min-height: 250px; }
  .hero-content h1 { font-size: 32px; }
  .courses-grid { grid-template-columns: 1fr; }
  .courses-grid-section { padding: 24px 16px; }
}
</style>

<template>
  <div class="course-detail" v-loading="loading">
    <template v-if="course">
      <!-- Hero Section -->
      <section class="hero-section">
        <div class="hero-bg"></div>
        <div class="hero-overlay"></div>
        <div class="hero-content">
          <div class="hero-tags">
            <el-tag type="danger" effect="dark" round>{{ course.category_display }}</el-tag>
            <el-tag effect="dark" round>{{ course.level_display }}</el-tag>
            <el-tag effect="dark" round>{{ course.age_group_display }}</el-tag>
            <el-tag :type="course.status === 'open' ? 'success' : 'danger'" effect="dark" round>{{ course.status_display }}</el-tag>
          </div>
          <h1>{{ course.name }}</h1>
          <div class="hero-meta">
            <span>👨‍🏫 {{ course.teacher_name || t('pending') }} {{ course.teacher_title }}</span>
            <span>📅 {{ course.schedule }}</span>
            <span>🕐 {{ course.duration }}</span>
            <span>📚 {{ t('totalLessons', { n: course.total_lessons }) }}</span>
            <span class="enrollment-badge" :class="course.enrollment_status">{{ course.current_students }}/{{ course.max_students }} {{ t('enrolledCount', { a: course.current_students, b: course.max_students }) }} <em v-if="course.enrollment_status === 'hot'">🔥 {{ t('hotEnrollment') }}</em><em v-if="course.enrollment_status === 'full'">🚫 {{ t('fullyBooked') }}</em></span>
            <span v-if="course.spots_left > 0">🔥 {{ t('spotsLeft', { n: course.spots_left }) }}</span>
          </div>
          <div class="hero-price">
            <span class="price">{{ t('yuan', { n: course.price }) }}</span>
            <span class="original-price" v-if="course.original_price > course.price">{{ t('originalPrice') }} {{ t('yuan', { n: course.original_price }) }}</span>
          </div>
        </div>
      </section>

      <!-- Content Area -->
      <div class="page-body">
        <div class="page-bg"></div>
        <div class="page-overlay"></div>
        <div class="detail-content">
          <el-row :gutter="32">
            <el-col :xs="24" :md="16">
              <!-- Description -->
              <div class="glass-section">
                <h3>📖 {{ t('courseDescription') }}</h3>
                <div class="course-description">{{ course.description }}</div>
              </div>

              <!-- Goals -->
              <div class="glass-section" v-if="course.goals_list && course.goals_list.length">
                <h3>🎯 {{ t('courseGoals') }}</h3>
                <ul class="goals-list">
                  <li v-for="g in course.goals_list" :key="g">{{ g }}</li>
                </ul>
              </div>

              <!-- Weekly Timetable Calendar -->
              <div class="glass-section" v-if="course.schedules && course.schedules.length">
                <h3>📅 {{ t('weeklyTimetable') }}</h3>
                <div class="weekly-calendar">
                  <div v-for="day in weekDays" :key="day.key" class="calendar-day">
                    <div class="day-header">{{ t(day.key) }}</div>
                    <div class="day-slots">
                      <template v-if="getSchedulesForDay(day.idx).length">
                        <div v-for="s in getSchedulesForDay(day.idx)" :key="s.id" class="schedule-slot">
                          <div class="slot-time">{{ formatSlotTime(s) }}</div>
                          <div class="slot-info">
                            <span class="slot-room" v-if="s.room">{{ s.room }}</span>
                            <span class="slot-teacher" v-if="s.teacher_name">{{ s.teacher_name }}</span>
                          </div>
                        </div>
                      </template>
                      <div v-else class="no-slot">-</div>
                    </div>
                  </div>
                </div>
                <div v-if="customSchedules.length" class="custom-schedules">
                  <h4>{{ langStore.lang === 'zh' ? '其他安排' : 'Other Arrangements' }}</h4>
                  <div v-for="s in customSchedules" :key="s.id" class="custom-schedule-item">
                    <span class="custom-date">{{ s.custom_date }}</span>
                    <span class="custom-time">{{ s.time_desc || formatSlotTime(s) }}</span>
                    <span v-if="s.teacher_name" class="custom-teacher">{{ s.teacher_name }}</span>
                  </div>
                </div>
              </div>

              <!-- Teachers -->
              <div class="glass-section" v-if="course.teachers_list && course.teachers_list.length">
                <h3>👨‍👩‍👧‍👦 {{ t('courseTeachers') }}</h3>
                <div class="teacher-list">
                  <div v-for="item in course.teachers_list" :key="item.id" class="teacher-item">
                    <div class="teacher-avatar" :style="{ background: item.color }">{{ '👩‍🏫' }}</div>
                    <div>
                      <h4>{{ item.name }} · {{ item.title }}</h4>
                      <p>{{ item.bio }}</p>
                      <div class="teacher-tags">
                        <el-tag size="small" v-for="s in item.specialties_list" :key="s" round>{{ s }}</el-tag>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </el-col>

            <el-col :xs="24" :md="8">
              <!-- Enrollment Card -->
              <div class="enroll-card">
                <h3>🛒 {{ t('enrollNow') }}</h3>
                <template v-if="userStore.isLoggedIn">
                  <template v-if="course.status === 'open'">
                    <el-form ref="enrollFormRef" :model="enrollForm" :rules="enrollRules" label-position="top" size="large">
                      <el-form-item :label="t('selectTeacher')" prop="teacher">
                        <el-select v-model="enrollForm.teacher" :placeholder="t('selectTeacher')" style="width: 100%" clearable>
                          <el-option v-for="item in course.teachers_list" :key="item.id" :label="item.name + ' - ' + item.title" :value="item.id" />
                        </el-select>
                      </el-form-item>
                      <el-form-item :label="t('childName')" prop="child_name">
                        <el-input v-model="enrollForm.child_name" :placeholder="t('childNamePlaceholder')" />
                      </el-form-item>
                      <el-form-item :label="t('childAge')" prop="child_age">
                        <el-input-number v-model="enrollForm.child_age" :min="course.age_min" :max="course.age_max" style="width: 100%" />
                      </el-form-item>
                      <el-form-item :label="t('parentPhone')" prop="parent_phone">
                        <el-input v-model="enrollForm.parent_phone" :placeholder="t('parentPhone')" />
                      </el-form-item>
                      <el-form-item :label="t('messageToTeacher')">
                        <el-input v-model="enrollForm.message" type="textarea" :rows="2" :placeholder="t('messageToTeacher')" />
                      </el-form-item>
                      <el-button type="primary" round :loading="enrolling" style="width: 100%" @click="handleEnroll">{{ t('confirmEnroll') }}</el-button>
                    </el-form>
                  </template>
                  <el-result v-else-if="course.status === 'full'" icon="warning" :title="t('courseFull')" :sub-title="t('courseFullDesc')" />
                  <el-result v-else icon="info" :title="t('enrollClosed')" :sub-title="t('enrollClosedDesc')" />
                </template>
                <template v-else>
                  <div class="login-tip">
                    <p>{{ t('loginTip') }}</p>
                    <el-button type="primary" round @click="router.push('/login?redirect=/course/' + id)">{{ t('goToLogin') }}</el-button>
                    <el-button round @click="router.push('/register')">{{ t('goToRegister') }}</el-button>
                  </div>
                </template>
              </div>
            </el-col>
          </el-row>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, reactive, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/store/user'
import { getCourseDetail, createEnrollment } from '@/api/course'
import { ElMessage } from 'element-plus'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore

const weekDays = [
  { key: 'monday', idx: 0 }, { key: 'tuesday', idx: 1 },
  { key: 'wednesday', idx: 2 }, { key: 'thursday', idx: 3 },
  { key: 'friday', idx: 4 }, { key: 'saturday', idx: 5 },
  { key: 'sunday', idx: 6 },
]

function getSchedulesForDay(weekday) {
  if (!course.value?.schedules) return []
  return course.value.schedules.filter(s => s.weekday === weekday && !s.custom_date)
}

const customSchedules = computed(() => {
  if (!course.value?.schedules) return []
  return course.value.schedules.filter(s => s.custom_date)
})

function formatSlotTime(s) {
  if (s.time_desc) return s.time_desc
  if (s.start_time && s.end_time) return String(s.start_time).substring(0,5) + ' - ' + String(s.end_time).substring(0,5)
  return ''
}
const route = useRoute()
const userStore = useUserStore()
const id = route.params.id
const loading = ref(false)
const enrolling = ref(false)
const course = ref(null)
const enrollFormRef = ref()

const enrollForm = reactive({
  teacher: null,
  child_name: '',
  child_age: null,
  parent_phone: '',
  message: '',
})

const enrollRules = {
  child_name: [{ required: true, message: t('childNamePlaceholder'), trigger: 'blur' }],
  child_age: [{ required: true, message: t('agePlaceholder'), trigger: 'change' }],
  parent_phone: [
    { required: true, message: t('parentPhone'), trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: t('invalidPhone'), trigger: 'blur' },
  ],
}

onMounted(async () => {
  loading.value = true
  try {
    course.value = await getCourseDetail(id)
    if (userStore.userInfo?.profile) {
      const p = userStore.userInfo.profile
      enrollForm.child_name = p.child_name || ''
      enrollForm.child_age = p.child_age || null
      enrollForm.parent_phone = p.phone || ''
    }
  } finally {
    loading.value = false
  }
})

async function handleEnroll() {
  await enrollFormRef.value.validate()
  enrolling.value = true
  try {
    await createEnrollment({ ...enrollForm, course: id })
    ElMessage.success(t('enrollSuccess'))
    // 不再手动 +1，刷新或下次拉取会拿到后端真实统计（含待确认）
    router.push('/my-courses')
  } finally {
    enrolling.value = false
  }
}
</script>

<style scoped>
.course-detail {
  min-height: 100vh;
  background: #0a0a1a;
}

/* Hero Section */
.hero-section {
  position: relative;
  padding: 80px 32px 60px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 380px;
}
.hero-bg {
  position: absolute;
  inset: 0;
  background: var(--asset-bg-hero-art) center/cover no-repeat;
}
.hero-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.88) 0%, rgba(118,75,162,0.88) 100%);
}
.hero-content {
  position: relative;
  z-index: 2;
  text-align: center;
  color: #fff;
  max-width: 800px;
  width: 100%;
}
.hero-tags {
  display: flex;
  gap: 8px;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 20px;
}
.hero-content h1 {
  font-size: 42px;
  font-weight: 300;
  letter-spacing: 3px;
  margin-bottom: 20px;
  text-shadow: 0 2px 20px rgba(0,0,0,0.3);
}
.hero-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  justify-content: center;
  font-size: 14px;
  opacity: 0.88;
  margin-bottom: 24px;
}
.enrollment-badge { display: inline-flex; align-items: center; gap: 4px; padding: 4px 14px; border-radius: 16px; font-size: 13px; background: rgba(103,194,58,0.2); color: #95d475; }
.enrollment-badge.hot { background: rgba(230,162,60,0.2); color: #f5c942; }
.enrollment-badge.full { background: rgba(245,108,108,0.2); color: #fab6b6; }
.enrollment-badge em { font-style: normal; }
.hero-price .price {
  font-size: 32px;
  font-weight: 700;
  color: #ffeaa7;
}
.hero-price .original-price {
  font-size: 14px;
  opacity: 0.6;
  text-decoration: line-through;
  margin-left: 12px;
}

/* Page Body */
.page-body {
  position: relative;
  min-height: 60vh;
}
.page-bg {
  position: fixed;
  inset: 0;
  background: var(--asset-bg-section-canvas) center/cover no-repeat;
  z-index: 0;
}
.page-overlay {
  position: fixed;
  inset: 0;
  background: linear-gradient(180deg, rgba(10,10,26,0.92) 0%, rgba(15,15,35,0.96) 100%);
  z-index: 0;
}
.detail-content {
  position: relative;
  z-index: 1;
  max-width: 1280px;
  margin: 0 auto;
  padding: 40px 24px 80px;
}

/* Glass Sections */
.glass-section {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 20px;
  padding: 28px 32px;
  margin-bottom: 20px;
}
.glass-section h3 {
  font-size: 20px;
  color: #fff;
  margin-bottom: 16px;
  font-weight: 400;
  letter-spacing: 0.5px;
}
.course-description {
  line-height: 1.9;
  color: rgba(255,255,255,0.7);
  font-size: 15px;
}
.goals-list {
  padding-left: 20px;
  list-style: none;
}
.goals-list li {
  line-height: 2.2;
  color: rgba(255,255,255,0.7);
  font-size: 15px;
  position: relative;
  padding-left: 8px;
}
.goals-list li::before {
  content: '✦';
  color: #667eea;
  margin-right: 10px;
  font-size: 12px;
}

/* Weekly Calendar */
.weekly-calendar { display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px; margin-bottom: 16px; }
.calendar-day { background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; min-height: 100px; overflow: hidden; }
.day-header { background: rgba(102,126,234,0.2); color: rgba(255,255,255,0.9); text-align: center; padding: 8px 0; font-size: 13px; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.06); }
.day-slots { padding: 8px 6px; }
.schedule-slot { background: rgba(102,126,234,0.15); border: 1px solid rgba(102,126,234,0.25); border-radius: 8px; padding: 8px; margin-bottom: 6px; }
.slot-time { font-size: 13px; color: #a5b4fc; font-weight: 600; margin-bottom: 4px; }
.slot-info { display: flex; flex-wrap: wrap; gap: 4px; font-size: 11px; color: rgba(255,255,255,0.5); }
.no-slot { text-align: center; color: rgba(255,255,255,0.15); font-size: 18px; padding: 16px 0; }
.custom-schedules { margin-top: 16px; }
.custom-schedules h4 { color: rgba(255,255,255,0.7); font-size: 14px; margin-bottom: 10px; }
.custom-schedule-item { display: flex; gap: 12px; align-items: center; padding: 10px 14px; background: rgba(255,255,255,0.04); border-radius: 10px; margin-bottom: 6px; font-size: 13px; color: rgba(255,255,255,0.65); }
.custom-date { color: #a5b4fc; font-weight: 600; }
.custom-time { flex: 1; }
.custom-teacher { color: rgba(255,255,255,0.4); }
@media (max-width: 900px) { .weekly-calendar { grid-template-columns: repeat(4, 1fr); } }
@media (max-width: 600px) { .weekly-calendar { grid-template-columns: repeat(2, 1fr); } }

/* Teacher List */
.teacher-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.teacher-item {
  display: flex;
  gap: 16px;
  padding: 16px;
  background: rgba(255,255,255,0.04);
  border-radius: 14px;
  border: 1px solid rgba(255,255,255,0.06);
  transition: all 0.3s;
}
.teacher-item:hover {
  background: rgba(255,255,255,0.08);
  border-color: rgba(255,255,255,0.12);
}
.teacher-avatar {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  flex-shrink: 0;
}
.teacher-item h4 {
  font-size: 15px;
  color: #fff;
  margin-bottom: 4px;
}
.teacher-item p {
  font-size: 13px;
  color: rgba(255,255,255,0.5);
  margin-bottom: 8px;
}
.teacher-tags {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

/* Enrollment Card - Glass */
.enroll-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 20px;
  padding: 28px;
  position: sticky;
  top: 80px;
}
.enroll-card h3 {
  font-size: 20px;
  margin-bottom: 24px;
  text-align: center;
  color: #fff;
  font-weight: 400;
}
.enroll-card :deep(.el-form-item__label) {
  color: rgba(255,255,255,0.7);
}
.enroll-card :deep(.el-input__wrapper) {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.1);
  box-shadow: none;
  border-radius: 10px;
}
.enroll-card :deep(.el-input__wrapper:hover) {
  border-color: rgba(255,255,255,0.2);
}
.enroll-card :deep(.el-input__wrapper.is-focus) {
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102,126,234,0.2);
}
.enroll-card :deep(.el-input__inner) {
  color: #fff;
}
.enroll-card :deep(.el-input__inner::placeholder) {
  color: rgba(255,255,255,0.3);
}
.enroll-card :deep(.el-textarea__inner) {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.1);
  color: #fff;
  border-radius: 10px;
  box-shadow: none;
}
.enroll-card :deep(.el-textarea__inner:hover) {
  border-color: rgba(255,255,255,0.2);
}
.enroll-card :deep(.el-textarea__inner:focus) {
  border-color: #667eea;
}
.enroll-card :deep(.el-input-number) {
  width: 100%;
}
.enroll-card :deep(.el-select) {
  width: 100%;
}
.enroll-card :deep(.el-select .el-input__wrapper) {
  background: rgba(255,255,255,0.06);
}
.enroll-card :deep(.el-result__title) {
  color: #fff;
}
.enroll-card :deep(.el-result__subtitle) {
  color: rgba(255,255,255,0.5);
}
.enroll-card :deep(.el-result__icon svg) {
  fill: rgba(255,255,255,0.6);
}
.login-tip {
  text-align: center;
  padding: 32px 0;
}
.login-tip p {
  margin-bottom: 16px;
  color: rgba(255,255,255,0.5);
}

/* Responsive */
@media (max-width: 768px) {
  .hero-section { padding: 48px 20px 40px; min-height: auto; }
  .hero-content h1 { font-size: 28px; }
  .hero-meta { gap: 12px; font-size: 13px; }
  .hero-price .price { font-size: 26px; }
  .glass-section { padding: 20px; }
  .enroll-card { position: static; margin-top: 20px; }
}
</style>

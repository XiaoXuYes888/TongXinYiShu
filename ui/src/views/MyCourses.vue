<template>
  <div class="my-courses-page">
    <!-- Hero Section -->
    <section class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('myCoursesTitle') }}</h1>
        <p>{{ t('myCoursesDesc') }}</p>
        <el-button class="timetable-btn" round @click="showTimetable = true">📅 {{ t('weeklyTimetable') }}</el-button>
      </div>
    </section>

    <div class="page-body">
      <div class="page-bg"></div>
      <div class="page-overlay"></div>
      <div class="page-content">
        <el-tabs v-model="activeTab" class="course-tabs">
          <el-tab-pane :label="t('allCourses')" name="all">
            <div v-if="enrollments.length === 0" class="empty">
              <div class="empty-icon">🎨</div>
              <p>{{ t('noEnrollments') }}</p>
              <el-button type="primary" round @click="router.push('/courses')">{{ t('browseCourses') }}</el-button>
            </div>
            <div v-else class="enrollment-list">
              <div v-for="item in enrollments" :key="item.id" class="enrollment-card">
                <div class="card-left">
                  <div class="course-emoji">🎨</div>
                </div>
                <div class="card-body">
                  <div class="card-header">
                    <h3>{{ item.course_name }}</h3>
                    <el-tag :type="statusType(item.status)">{{ item.status_display }}</el-tag>
                  </div>
                  <div class="card-meta">
                    <span v-if="item.course_level">📚 {{ item.course_level }}</span>
                    <span v-if="item.teacher_name">👨‍🏫 {{ item.teacher_name }}</span>
                    <span>👶 {{ item.child_name }} ({{ item.child_age }}{{ t('yearsOld') }})</span>
                    <span>📞 {{ item.parent_phone }}</span>
                  </div>
                  <div class="card-footer">
                    <span class="time">{{ t('enrolledAt') }}: {{ formatDate(item.created_at) }}</span>
                    <el-button size="small" round @click="router.push('/course/' + item.course)">{{ t('browseCourses') }}</el-button>
                  </div>
                </div>
              </div>
            </div>
          </el-tab-pane>

          <el-tab-pane :label="t('confirmed')" name="confirmed">
            <div v-if="confirmedList.length === 0" class="empty">
              <p>{{ t('noConfirmed') }}</p>
            </div>
            <div v-else class="enrollment-list">
              <div v-for="item in confirmedList" :key="item.id" class="enrollment-card">
                <div class="card-left">
                  <div class="course-emoji confirmed">✅</div>
                </div>
                <div class="card-body">
                  <div class="card-header">
                    <h3>{{ item.course_name }}</h3>
                    <el-tag type="success">{{ item.status_display }}</el-tag>
                  </div>
                  <div class="card-meta">
                    <span v-if="item.course_level">📚 {{ item.course_level }}</span>
                    <span v-if="item.teacher_name">👨‍🏫 {{ item.teacher_name }}</span>
                    <span>👶 {{ item.child_name }} ({{ item.child_age }}{{ t('yearsOld') }})</span>
                  </div>
                  <div class="card-footer">
                    <span class="time">{{ t('enrolledAt') }}: {{ formatDate(item.created_at) }}</span>
                    <div class="card-actions">
                      <el-button size="small" round @click="router.push('/course/' + item.course)">{{ t('browseCourses') }}</el-button>
                      <el-button size="small" type="warning" round @click="openReviewDialog(item.course)">{{ t('reviewCourse') }}</el-button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </el-tab-pane>

          <el-tab-pane :label="t('pendingCourses')" name="pending">
            <div v-if="pendingList.length === 0" class="empty">
              <p>{{ t('noPending') }}</p>
            </div>
            <div v-else class="enrollment-list">
              <div v-for="item in pendingList" :key="item.id" class="enrollment-card">
                <div class="card-left">
                  <div class="course-emoji pending">⏰</div>
                </div>
                <div class="card-body">
                  <div class="card-header">
                    <h3>{{ item.course_name }}</h3>
                    <el-tag type="warning">{{ item.status_display }}</el-tag>
                  </div>
                  <div class="card-meta">
                    <span v-if="item.course_level">📚 {{ item.course_level }}</span>
                    <span v-if="item.teacher_name">👨‍🏫 {{ item.teacher_name }}</span>
                    <span>👶 {{ item.child_name }} ({{ item.child_age }}{{ t('yearsOld') }})</span>
                  </div>
                  <div class="card-footer">
                    <span class="time">{{ t('enrolledAt') }}: {{ formatDate(item.created_at) }}</span>
                  </div>
                </div>
              </div>
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>
    </div>

    <!-- Review Dialog -->
    <el-dialog
      v-model="reviewDialogVisible"
      :title="t('reviewCourse')"
      width="480px"
      :close-on-click-modal="false"
      class="review-dialog"
    >
      <div class="review-dialog-body">
        <div class="review-star-selector">
          <span
            v-for="star in 5"
            :key="star"
            class="review-star-btn"
            :class="{ active: star <= reviewForm.rating }"
            @click="reviewForm.rating = star"
          >⭐</span>
        </div>
        <p v-if="reviewForm.rating === 0" class="review-hint">{{ t('pleaseRate') }}</p>
        <el-input
          v-model="reviewForm.content"
          type="textarea"
          :rows="4"
          :placeholder="t('reviewContent')"
          maxlength="500"
          show-word-limit
        />
      </div>
      <template #footer>
        <el-button round @click="reviewDialogVisible = false">{{ t('cancel') }}</el-button>
        <el-button type="primary" round :disabled="reviewForm.rating === 0" @click="submitReview">{{ t('submitReview') }}</el-button>
      </template>
    </el-dialog>

    <!-- Timetable Dialog -->
    <el-dialog
      v-model="showTimetable"
      :title="t('weeklyTimetable')"
      width="90%"
      :close-on-click-modal="true"
      class="timetable-dialog"
    >
      <div v-if="timetableLoading" class="timetable-empty">加载中...</div>
      <div v-else-if="timetable.length === 0 && customTimetable.length === 0" class="timetable-empty">{{ langStore.lang === 'zh' ? '暂无课程安排' : 'No schedule yet' }}</div>
      <div v-else>
        <div class="timetable-calendar">
          <div v-for="day in weekDays" :key="day.key" class="tt-day">
            <div class="tt-day-header">{{ t(day.key) }}</div>
            <div class="tt-day-body">
              <template v-if="getTimetableForDay(day.idx).length">
                <div v-for="s in getTimetableForDay(day.idx)" :key="s.id" class="tt-slot">
                  <div class="tt-slot-time">{{ s.time_desc || (s.start_time ? s.start_time.substring(0,5) + '-' + (s.end_time ? s.end_time.substring(0,5) : '') : '') }}</div>
                  <div class="tt-slot-course">{{ s.course_name }}</div>
                  <div class="tt-slot-meta">
                    <span v-if="s.teacher_name">👤 {{ s.teacher_name }}</span>
                    <span v-if="s.room">📍 {{ s.room }}</span>
                  </div>
                </div>
              </template>
              <div v-else class="tt-no-slot">-</div>
            </div>
          </div>
        </div>
        <div v-if="customTimetable.length" style="margin-top:16px;">
          <h4 style="color:rgba(255,255,255,0.7);font-size:14px;margin-bottom:10px;">{{ langStore.lang === 'zh' ? '其他安排' : 'Other Arrangements' }}</h4>
          <div v-for="s in customTimetable" :key="s.id" class="tt-slot" style="display:flex;gap:12px;align-items:center;padding:10px 14px;margin-bottom:6px;">
            <span>{{ s.custom_date }}</span>
            <span>{{ s.time_desc || (s.start_time ? s.start_time.substring(0,5) + '-' + (s.end_time ? s.end_time.substring(0,5) : '') : '') }}</span>
            <span v-if="s.course_name">📚 {{ s.course_name }}</span>
            <span v-if="s.teacher_name">👤 {{ s.teacher_name }}</span>
          </div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Loading } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { getMyEnrollments, createReview } from '@/api/course'
import request from '@/utils/request'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const userStore = useUserStore()
const activeTab = ref('all')
const enrollments = ref([])
// Timetable
const showTimetable = ref(false)
const timetable = ref([])
const timetableLoading = ref(false)
const weekDays = [
  { key: 'monday', idx: 0 }, { key: 'tuesday', idx: 1 },
  { key: 'wednesday', idx: 2 }, { key: 'thursday', idx: 3 },
  { key: 'friday', idx: 4 }, { key: 'saturday', idx: 5 },
  { key: 'sunday', idx: 6 },
]
const customTimetable = computed(() => timetable.value.filter(s => s.custom_date))
function getTimetableForDay(weekday) { return timetable.value.filter(s => s.weekday === weekday && !s.custom_date) }
function formatSlotTime(s) {
  if (s.time_desc) return s.time_desc
  if (s.start_time && s.end_time) return String(s.start_time).substring(0,5) + ' - ' + String(s.end_time).substring(0,5)
  return ''
}
async function fetchTimetable() {
  timetableLoading.value = true
  try { const data = await request.get('/courses/enrollment/timetable/'); timetable.value = data.results || data }
  catch (e) { console.error(e) }
  finally { timetableLoading.value = false }
}

const confirmedList = computed(() => enrollments.value.filter(e => e.status === 'confirmed'))
const pendingList = computed(() => enrollments.value.filter(e => e.status === 'pending'))

function statusType(s) {
  return { confirmed: 'success', pending: 'warning', cancelled: 'info' }[s] || 'info'
}

function formatDate(d) {
  if (!d) return ''
  return new Date(d).toLocaleDateString('zh-CN')
}

onMounted(async () => {
  if (!userStore.isLoggedIn) {
    router.push('/login?redirect=/my-courses')
    return
  }
  try {
    const res = await getMyEnrollments()
    enrollments.value = Array.isArray(res) ? res : (res.results || [])
  } catch (e) { /* ignore */ }
})

const reviewDialogVisible = ref(false)
const reviewForm = ref({ rating: 0, content: '', course: null })

function openReviewDialog(courseId) {
  reviewForm.value = { rating: 0, content: '', course: courseId }
  reviewDialogVisible.value = true
}

async function submitReview() {
  if (reviewForm.value.rating === 0) {
    ElMessage.warning(t('pleaseRate'))
    return
  }
  try {
    await createReview({
      course: reviewForm.value.course,
      rating: reviewForm.value.rating,
      content: reviewForm.value.content
    })
    ElMessage.success(t('reviewSuccess'))
    reviewDialogVisible.value = false
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || t('pleaseRate'))
  }
}
</script>

<style scoped>
.my-courses-page {
  min-height: 100vh;
  background: #0a0a1a;
}

/* Hero Section */
.hero-section {
  position: relative;
  height: 340px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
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
}
.hero-content h1 {
  font-size: 40px;
  font-weight: 300;
  letter-spacing: 3px;
  margin-bottom: 12px;
}
.hero-content p {
  font-size: 17px;
  opacity: 0.85;
  font-weight: 300;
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
.page-content {
  position: relative;
  z-index: 1;
  max-width: 960px;
  margin: 0 auto;
  padding: 40px 24px 60px;
}

/* Tabs */
.course-tabs :deep(.el-tabs__header) {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 16px;
  padding: 4px 16px;
  margin-bottom: 28px;
}
.course-tabs :deep(.el-tabs__item) {
  color: rgba(255,255,255,0.6);
  font-size: 15px;
  height: 48px;
  line-height: 48px;
}
.course-tabs :deep(.el-tabs__item.is-active) {
  color: #fff;
}
.course-tabs :deep(.el-tabs__active-bar) {
  background: linear-gradient(135deg, #667eea, #764ba2);
  height: 3px;
  border-radius: 2px;
}
.course-tabs :deep(.el-tabs__nav-wrap::after) {
  display: none;
}

/* Empty State */
.empty {
  text-align: center;
  padding: 60px 20px;
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 16px;
}
.empty-icon {
  font-size: 64px;
  margin-bottom: 16px;
  opacity: 0.4;
}
.empty p {
  color: rgba(255,255,255,0.5);
  margin-bottom: 20px;
}

/* Enrollment Cards - Glassmorphism */
.enrollment-card {
  background: rgba(255,255,255,0.07);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 16px;
  padding: 22px;
  margin-bottom: 14px;
  display: flex;
  gap: 16px;
  align-items: center;
  transition: all 0.3s ease;
}
.enrollment-card:hover {
  transform: translateY(-3px);
  background: rgba(255,255,255,0.11);
  border-color: rgba(255,255,255,0.2);
  box-shadow: 0 12px 32px rgba(0,0,0,0.3);
}
.card-left .course-emoji {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background: linear-gradient(135deg, #ffecd2, #fcb69f);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
}
.card-left .course-emoji.confirmed {
  background: linear-gradient(135deg, #43e97b, #38f9d7);
}
.card-left .course-emoji.pending {
  background: linear-gradient(135deg, #ffecd2, #fcb69f);
}
.card-body {
  flex: 1;
}
.card-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}
.card-header h3 {
  font-size: 16px;
  color: #fff;
  margin: 0;
}
.card-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  font-size: 13px;
  color: rgba(255,255,255,0.55);
  margin-bottom: 8px;
}
.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.card-footer .time {
  font-size: 12px;
  color: rgba(255,255,255,0.35);
}
.card-actions {
  display: flex;
  gap: 8px;
}

/* Review Dialog - Glass */
.review-dialog :deep(.el-dialog) {
  background: rgba(30,30,60,0.9);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 20px;
  box-shadow: 0 24px 64px rgba(0,0,0,0.4);
}
.review-dialog :deep(.el-dialog__title) {
  color: #fff;
  font-weight: 300;
  font-size: 20px;
}
.review-dialog :deep(.el-dialog__header) {
  border-bottom: 1px solid rgba(255,255,255,0.08);
  padding-bottom: 16px;
}
.review-dialog :deep(.el-dialog__body) {
  padding: 24px;
}
.review-dialog-body {
  padding: 0;
}
.review-star-selector {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
  justify-content: center;
}
.review-star-btn {
  font-size: 36px;
  cursor: pointer;
  transition: color 0.2s, transform 0.2s;
  filter: grayscale(1);
  opacity: 0.4;
}
.review-star-btn:hover {
  transform: scale(1.2);
}
.review-star-btn.active {
  filter: grayscale(0);
  opacity: 1;
}
.review-hint {
  text-align: center;
  color: #f56c6c;
  font-size: 13px;
  margin-bottom: 12px;
}
.review-dialog :deep(.el-textarea__inner) {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  color: #fff;
  border-radius: 12px;
}
.review-dialog :deep(.el-textarea__inner::placeholder) {
  color: rgba(255,255,255,0.35);
}
.review-dialog :deep(.el-input__count) {
  color: rgba(255,255,255,0.35);
}

/* Responsive */
@media (max-width: 768px) {
  .hero-section { height: 260px; }
  .hero-content h1 { font-size: 28px; }
  .enrollment-card { flex-direction: column; align-items: flex-start; }
  .card-footer { flex-direction: column; align-items: flex-start; gap: 12px; }
  .card-actions { width: 100%; }
}

/* Timetable Button */
.timetable-btn {
  margin-top: 20px;
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.3) !important;
  color: #fff !important;
  font-size: 15px;
  backdrop-filter: blur(10px);
}
.timetable-btn:hover {
  background: rgba(255,255,255,0.25) !important;
  border-color: rgba(255,255,255,0.5) !important;
}

/* Timetable Dialog */
.timetable-dialog :deep(.el-dialog) {
  background: rgba(20,20,45,0.95);
  backdrop-filter: blur(24px);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 20px;
}
.timetable-dialog :deep(.el-dialog__title) { color: #fff; }
.timetable-dialog :deep(.el-dialog__header) { border-bottom: 1px solid rgba(255,255,255,0.08); }
.timetable-dialog :deep(.el-dialog__body) { padding: 20px; }
.timetable-empty { text-align: center; color: rgba(255,255,255,0.4); padding: 40px 0; }

.timetable-calendar {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 6px;
}
.tt-day {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 10px;
  min-height: 110px;
  overflow: hidden;
}
.tt-day-header {
  background: rgba(102,126,234,0.2);
  color: rgba(255,255,255,0.9);
  text-align: center;
  padding: 6px 0;
  font-size: 12px;
  font-weight: 600;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}
.tt-day-body { padding: 6px; }
.tt-slot {
  background: rgba(102,126,234,0.15);
  border: 1px solid rgba(102,126,234,0.25);
  border-radius: 8px;
  padding: 6px 8px;
  margin-bottom: 4px;
}
.tt-slot-time { font-size: 12px; color: #a5b4fc; font-weight: 600; }
.tt-slot-course { font-size: 12px; color: #fff; margin: 2px 0; }
.tt-slot-meta { font-size: 10px; color: rgba(255,255,255,0.4); display: flex; gap: 6px; }
.tt-no-slot { text-align: center; color: rgba(255,255,255,0.12); font-size: 18px; padding: 20px 0; }
.tt-custom-section {
  grid-column: 1 / -1;
  color: rgba(255,255,255,0.6);
  font-size: 13px;
  margin-top: 12px;
  padding-bottom: 6px;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}
.tt-custom-item {
  grid-column: 1 / -1;
  display: flex;
  gap: 12px;
  padding: 8px 12px;
  background: rgba(255,255,255,0.04);
  border-radius: 8px;
  margin-top: 4px;
  font-size: 13px;
  color: rgba(255,255,255,0.6);
}
.tt-custom-date { color: #a5b4fc; font-weight: 600; }
.tt-custom-time { flex: 1; }
.tt-custom-course { color: #fff; }

@media (max-width: 900px) {
  .timetable-calendar { grid-template-columns: repeat(4, 1fr); }
  .timetable-dialog :deep(.el-dialog) { width: 95% !important; }
}
@media (max-width: 600px) {
  .timetable-calendar { grid-template-columns: repeat(2, 1fr); }
}
</style>

<template>
  <div class="teachers-page">
    <!-- Hero Section -->
    <section class="teachers-hero">
      <div class="hero-bg" :style="{ backgroundImage: 'var(--asset-bg-section-art)' }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('teachersTitle') }}</h1>
        <p>{{ t('teachersDesc') }}</p>
      </div>
    </section>

    <!-- Teachers Grid -->
    <section class="teachers-section" ref="gridRef">
      <div class="section-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-purple)' }"></div>
      <div class="section-overlay"></div>
      <div class="section-content" :class="{ visible: gridVisible }">
        <h2>{{ t('teachersTitle') }}</h2>

        <!-- Loading -->
        <div v-if="loading" class="loading-box">
          <el-icon class="is-loading" :size="32" color="rgba(255,255,255,0.6)"><Loading /></el-icon>
        </div>

        <!-- Empty -->
        <div v-else-if="teachers.length === 0" class="empty-box">
          <p>{{ langStore.lang === 'zh' ? '暂无教师信息' : 'No teachers yet' }}</p>
        </div>

        <!-- Teacher Cards -->
        <div v-else class="teachers-grid">
          <div v-for="teacher in teachers" :key="teacher.id" class="teacher-card glass-card">
            <div class="teacher-avatar" :style="{ background: teacher.color || 'linear-gradient(135deg, #ff9a9e, #fecfef)' }">
              <img v-if="teacher.avatar" :src="teacher.avatar" class="avatar-img" />
              <span v-else class="avatar-emoji">{{ '👩‍🏫' }}</span>
            </div>
            <h3>{{ teacher.name }}</h3>
            <p class="teacher-title">{{ teacher.title }}</p>
            <p class="teacher-desc">{{ teacher.bio }}</p>
            <div class="teacher-tags" v-if="teacher.specialties_list && teacher.specialties_list.length">
              <span class="tag" v-for="tag in teacher.specialties_list" :key="tag">{{ tag }}</span>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Loading } from '@element-plus/icons-vue'
import { useLangStore } from '@/store/lang'
import request from '@/utils/request'

const langStore = useLangStore()
const { t } = langStore

const gridRef = ref(null)
const gridVisible = ref(false)
const teachers = ref([])
const loading = ref(false)

async function fetchTeachers() {
  loading.value = true
  try {
    const data = await request.get('/courses/teachers/')
    teachers.value = data.results || data
  } catch (e) {
    console.error('Failed to load teachers:', e)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchTeachers()

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        gridVisible.value = true
      }
    })
  }, { threshold: 0.1 })

  if (gridRef.value) observer.observe(gridRef.value)
})
</script>

<style scoped>
.teachers-page { background: #0d0d1a; }

.teachers-hero {
  position: relative; height: 60vh; min-height: 400px; overflow: hidden;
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

.teachers-section {
  position: relative; overflow: hidden; padding: 100px 24px;
}
.section-bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
}
.section-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.9) 0%, rgba(118,75,162,0.9) 100%);
}
.section-content {
  position: relative; z-index: 1; max-width: 1280px; margin: 0 auto;
  opacity: 0; transform: translateY(40px);
  transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}
.section-content.visible {
  opacity: 1; transform: translateY(0);
}
.section-content h2 {
  text-align: center; font-size: 36px; color: #fff;
  margin-bottom: 48px; font-weight: 300; letter-spacing: 2px;
}

.loading-box, .empty-box {
  text-align: center; padding: 80px 0; color: rgba(255,255,255,0.5);
  font-size: 16px;
}

.teachers-grid {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px;
}

.glass-card {
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 20px;
  padding: 32px 24px;
  color: #fff;
}

.teacher-card {
  text-align: center; transition: all 0.4s;
}
.teacher-card:hover {
  transform: translateY(-8px);
  background: rgba(255,255,255,0.2);
  box-shadow: 0 16px 40px rgba(0,0,0,0.25);
}

.teacher-avatar {
  width: 100px; height: 100px; border-radius: 50%;
  margin: 0 auto 20px;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 8px 24px rgba(0,0,0,0.2);
  overflow: hidden;
}
.avatar-img {
  width: 100%; height: 100%; object-fit: cover;
}
.avatar-emoji {
  font-size: 48px;
}
.teacher-card h3 {
  font-size: 20px; margin-bottom: 6px; font-weight: 600;
}
.teacher-title {
  font-size: 13px; color: #ff9a9e; margin-bottom: 14px; font-weight: 500;
}
.teacher-desc {
  font-size: 13px; opacity: 0.7; line-height: 1.7; margin-bottom: 16px;
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
}
.teacher-tags {
  display: flex; justify-content: center; gap: 8px; flex-wrap: wrap;
}
.tag {
  display: inline-block; padding: 4px 14px; border-radius: 20px;
  font-size: 12px; background: rgba(255,255,255,0.15);
  border: 1px solid rgba(255,255,255,0.2);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}

@media (max-width: 1024px) {
  .teachers-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 768px) {
  .teachers-hero { height: 40vh; min-height: 280px; }
  .hero-content h1 { font-size: 32px; }
  .teachers-grid { grid-template-columns: 1fr; }
  .teachers-section { padding: 60px 20px; }
  .section-content h2 { font-size: 28px; }
}
</style>

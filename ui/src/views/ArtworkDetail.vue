<template>
  <div class="artwork-detail" v-loading="loading">
    <template v-if="artwork">
      <!-- Hero Banner -->
      <section class="hero-section">
        <div class="hero-bg"></div>
        <div class="hero-overlay"></div>
        <div class="hero-content">
          <el-button class="back-btn" round @click="router.back()">← {{ t('back') }}</el-button>
          <h1>{{ artwork.title }}</h1>
          <p class="hero-subtitle">{{ artwork.artist_name }} · {{ artwork.artist_age }}{{ t('yearsOld') }}</p>
        </div>
      </section>

      <!-- Content Area -->
      <div class="page-body">
        <div class="page-bg"></div>
        <div class="page-overlay"></div>
        <div class="detail-content">
          <!-- Image Section -->
          <div class="image-section">
            <div class="image-card">
              <el-image :src="artwork.image" :alt="artwork.title" fit="contain" class="main-image" />
            </div>
          </div>

          <!-- Info Section -->
          <div class="info-section">
            <div class="info-card">
              <h2>{{ artwork.title }}</h2>
              <div class="info-grid">
                <div class="info-row">
                  <span class="info-label">{{ t('artist') }}</span>
                  <span class="info-value">{{ artwork.artist_name }}</span>
                </div>
                <div class="info-row">
                  <span class="info-label">{{ t('ageLabel') }}</span>
                  <span class="info-value">{{ artwork.artist_age }}{{ t('yearsOld') }}</span>
                </div>
                <div class="info-row">
                  <span class="info-label">{{ t('categoryLabel') }}</span>
                  <span class="info-value">{{ artwork.category_name || t('uncategorized') }}</span>
                </div>
                <div class="info-row">
                  <span class="info-label">{{ t('views') }}</span>
                  <span class="info-value">{{ artwork.views }} {{ t('times') }}</span>
                </div>
                <div class="info-row">
                  <span class="info-label">{{ t('likes') }}</span>
                  <span class="info-value">{{ artwork.likes }} {{ t('times') }}</span>
                </div>
                <div class="info-row">
                  <span class="info-label">{{ t('publishTime') }}</span>
                  <span class="info-value">{{ formatDate(artwork.created_at) }}</span>
                </div>
              </div>
            </div>

            <!-- Description -->
            <div class="description-card" v-if="artwork.description">
              <h4>{{ t('artworkDesc') }}</h4>
              <p>{{ artwork.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { getArtwork } from '@/api/artwork'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const route = useRoute()
const loading = ref(false)
const artwork = ref(null)

onMounted(async () => {
  loading.value = true
  try {
    artwork.value = await getArtwork(route.params.id)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.artwork-detail {
  min-height: 100vh;
  background: #0a0a1a;
}

/* Hero Section */
.hero-section {
  position: relative;
  height: 360px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}
.hero-bg {
  position: absolute;
  inset: 0;
  background: var(--asset-bg-hero-gallery) center/cover no-repeat;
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
  padding: 0 24px;
}
.back-btn {
  position: absolute;
  top: -120px;
  left: 24px;
  background: rgba(255,255,255,0.15);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.25);
  color: #fff;
  z-index: 10;
}
.back-btn:hover {
  background: rgba(255,255,255,0.25);
}
.hero-content h1 {
  font-size: 42px;
  font-weight: 300;
  letter-spacing: 3px;
  margin-bottom: 12px;
  text-shadow: 0 2px 20px rgba(0,0,0,0.3);
}
.hero-subtitle {
  font-size: 18px;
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

/* Detail Content */
.detail-content {
  position: relative;
  z-index: 1;
  max-width: 1100px;
  margin: 0 auto;
  padding: 48px 24px 80px;
  display: flex;
  gap: 32px;
}

/* Image Section */
.image-section {
  flex: 1;
  max-width: 520px;
}
.image-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 20px;
  padding: 20px;
  overflow: hidden;
}
.main-image {
  width: 100%;
  max-height: 560px;
  border-radius: 12px;
}

/* Info Section */
.info-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.info-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 20px;
  padding: 28px;
}
.info-card h2 {
  font-size: 26px;
  color: #fff;
  margin-bottom: 24px;
  font-weight: 300;
  letter-spacing: 1px;
}
.info-grid {
  display: flex;
  flex-direction: column;
  gap: 0;
}
.info-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 0;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}
.info-row:last-child {
  border-bottom: none;
}
.info-label {
  font-size: 14px;
  color: rgba(255,255,255,0.45);
  font-weight: 400;
}
.info-value {
  font-size: 15px;
  color: #fff;
  font-weight: 500;
}

/* Description Card */
.description-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 20px;
  padding: 28px;
}
.description-card h4 {
  font-size: 18px;
  color: #fff;
  margin-bottom: 12px;
  font-weight: 400;
}
.description-card p {
  line-height: 1.9;
  color: rgba(255,255,255,0.7);
  font-size: 15px;
}

/* Responsive */
@media (max-width: 768px) {
  .hero-section { height: 280px; }
  .hero-content h1 { font-size: 28px; }
  .detail-content { flex-direction: column; padding: 24px 16px 60px; }
  .image-section { max-width: 100%; }
  .back-btn { top: -140px; left: 16px; }
}
</style>

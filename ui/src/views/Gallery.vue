<template>
  <div class="gallery-page">
    <!-- Hero Section -->
    <section class="gallery-hero">
      <div class="hero-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-gallery)' }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('galleryTitle') }}</h1>
        <p>{{ t('galleryDesc') }}</p>
      </div>
    </section>

    <!-- Filter Bar -->
    <div class="filter-section">
      <div class="filter-inner">
        <div class="filter-tabs">
          <span
            class="filter-tab"
            :class="{ active: !currentCategory }"
            @click="currentCategory = null; loadArtworks()"
          >{{ t('all') }}</span>
          <span
            v-for="cat in categories"
            :key="cat.id"
            class="filter-tab"
            :class="{ active: currentCategory === cat.id }"
            @click="currentCategory = cat.id; loadArtworks()"
          >{{ cat.name }}</span>
        </div>
        <el-input
          v-model="searchText"
          :placeholder="t('searchPlaceholder')"
          class="search-input"
          clearable
          @clear="loadArtworks"
          @keyup.enter="loadArtworks"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>
      </div>
    </div>

    <!-- Gallery Grid -->
    <div class="gallery-grid-section" v-loading="loading">
      <div class="gallery-grid">
        <div
          v-for="(item, idx) in artworks"
          :key="item.id"
          class="gallery-item"
          @click="router.push('/artwork/' + item.id)"
        >
          <div class="card-image" :style="cardBg(idx)">
            <img v-if="item.image" :src="item.image" :alt="item.title" />
            <div v-else class="card-placeholder">
              <span>{{ emojiList[idx % 4] }}</span>
            </div>
            <div class="card-overlay">
              <div class="overlay-content">
                <h3>{{ item.title }}</h3>
                <p>{{ item.artist_name }} · {{ item.artist_age }}{{ t('yearsOld') }}</p>
                <div class="overlay-stats">
                  <span>❤️ {{ item.likes || 0 }}</span>
                  <span>👁️ {{ item.views || 0 }}</span>
                </div>
              </div>
            </div>
          </div>
          <div class="card-info">
            <div class="card-info-left">
              <h4>{{ item.title }}</h4>
              <p class="artist">🎨 {{ item.artist_name }} · {{ item.artist_age }}{{ t('yearsOld') }}</p>
            </div>
            <div class="card-info-right">
              <span class="like-count">❤️ {{ item.likes || 0 }}</span>
            </div>
          </div>
        </div>
      </div>

      <div v-if="!loading && artworks.length === 0" class="empty-state">
        <div class="empty-icon">🎨</div>
        <p>{{ t('noArtworks') }}</p>
      </div>
    </div>

    <div class="pagination-wrap" v-if="total > pageSize">
      <el-pagination
        v-model:current-page="currentPage"
        :page-size="pageSize"
        :total="total"
        layout="prev, pager, next"
        @current-change="loadArtworks"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getArtworks, getCategories } from '@/api/artwork'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const loading = ref(false)
const artworks = ref([])
const categories = ref([])
const currentCategory = ref(null)
const searchText = ref('')
const currentPage = ref(1)
const pageSize = ref(12)
const total = ref(0)
const emojiList = ['🎨', '🖼️', '✍️', '🌈']

const bgGradients = [
  'linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%)',
  'linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%)',
  'linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%)',
  'linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%)',
  'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
]

function cardBg(idx) {
  return { background: bgGradients[idx % bgGradients.length] }
}

async function loadCategories() {
  try {
    const res = await getCategories()
    categories.value = res.results || res
  } catch (e) { /* ignore */ }
}

async function loadArtworks() {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      status: 'published',
    }
    if (currentCategory.value) params.category = currentCategory.value
    if (searchText.value) params.search = searchText.value
    const res = await getArtworks(params)
    artworks.value = res.results || res
    total.value = res.count || artworks.value.length
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadCategories()
  loadArtworks()
})
</script>

<style scoped>
.gallery-page { background: #0d0d1a; }

.gallery-hero {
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

/* Glassmorphism Filter Bar */
.filter-section {
  position: sticky; top: 64px; z-index: 50;
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255,255,255,0.1);
}
.filter-inner {
  max-width: 1280px; margin: 0 auto;
  padding: 16px 24px;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.filter-tabs {
  display: flex; gap: 8px; flex-wrap: wrap;
}
.filter-tab {
  padding: 8px 20px; border-radius: 24px; font-size: 14px;
  cursor: pointer; transition: all 0.3s;
  background: rgba(255,255,255,0.08);
  color: rgba(255,255,255,0.6);
  white-space: nowrap;
  border: 1px solid rgba(255,255,255,0.1);
}
.filter-tab:hover {
  background: rgba(255,255,255,0.15);
  color: #fff;
  border-color: rgba(102, 126, 234, 0.4);
}
.filter-tab.active {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: #fff; font-weight: 500;
  box-shadow: 0 4px 16px rgba(102, 126, 234, 0.4);
  border-color: transparent;
}
.search-input {
  width: 260px; flex-shrink: 0;
}

/* Masonry Grid */
.gallery-grid-section {
  max-width: 1280px; margin: 0 auto;
  padding: 32px 24px; min-height: 400px;
}
.gallery-grid {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px;
}
.gallery-item {
  border-radius: 16px; overflow: hidden; cursor: pointer;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.08);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  transition: all 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}
.gallery-item:hover {
  transform: translateY(-10px) scale(1.02);
  box-shadow: 0 24px 48px rgba(0,0,0,0.3);
  background: rgba(255,255,255,0.12);
  border-color: rgba(255,255,255,0.2);
}
.card-image {
  position: relative; overflow: hidden; height: 280px;
}
.gallery-item:nth-child(5n+1) .card-image { height: 300px; }
.gallery-item:nth-child(5n+2) .card-image { height: 260px; }
.gallery-item:nth-child(5n+3) .card-image { height: 340px; }
.gallery-item:nth-child(5n+4) .card-image { height: 280px; }
.gallery-item:nth-child(5n+5) .card-image { height: 320px; }
.card-image img {
  width: 100%; height: 100%; object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}
.gallery-item:hover .card-image img {
  transform: scale(1.1);
}
.card-placeholder {
  width: 100%; height: 100%;
  display: flex; align-items: center; justify-content: center; font-size: 64px;
}
.card-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.8) 0%, rgba(0,0,0,0.15) 50%, transparent 100%);
  opacity: 0; transition: opacity 0.5s;
  display: flex; align-items: flex-end; padding: 24px;
}
.gallery-item:hover .card-overlay { opacity: 1; }
.overlay-content {
  color: #fff; transform: translateY(15px); transition: transform 0.5s;
}
.gallery-item:hover .overlay-content { transform: translateY(0); }
.overlay-content h3 {
  font-size: 18px; font-weight: 600; margin-bottom: 4px; letter-spacing: 1px;
}
.overlay-content p {
  font-size: 13px; opacity: 0.8; margin-bottom: 8px;
}
.overlay-stats {
  display: flex; gap: 16px; font-size: 13px; opacity: 0.6;
}
.card-info {
  padding: 16px; display: flex; justify-content: space-between; align-items: center;
}
.card-info-left h4 {
  font-size: 15px; color: #fff; margin-bottom: 4px; font-weight: 600;
}
.card-info-left .artist {
  font-size: 13px; color: rgba(255,255,255,0.5);
}
.like-count {
  font-size: 13px; color: rgba(255,255,255,0.4);
}

/* Empty */
.empty-state { text-align: center; padding: 80px 20px; }
.empty-icon { font-size: 64px; margin-bottom: 16px; opacity: 0.4; }
.empty-state p { color: rgba(255,255,255,0.5); font-size: 16px; }

/* Pagination */
.pagination-wrap {
  display: flex; justify-content: center; padding: 16px 24px 48px;
}

/* Responsive */
@media (max-width: 1024px) {
  .gallery-grid { grid-template-columns: repeat(3, 1fr); }
}
@media (max-width: 768px) {
  .gallery-hero { height: 35vh; min-height: 250px; }
  .hero-content h1 { font-size: 28px; letter-spacing: 3px; }
  .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 12px; }
  .filter-inner { flex-direction: column; align-items: stretch; }
  .search-input { width: 100%; }
  .filter-tabs { overflow-x: auto; flex-wrap: nowrap; padding-bottom: 4px; }
}
</style>

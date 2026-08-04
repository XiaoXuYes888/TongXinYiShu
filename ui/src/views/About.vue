<template>
  <div class="about-page">
    <!-- Hero Section -->
    <section class="about-hero">
      <div class="hero-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-art)' }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('aboutTitle') }}</h1>
        <p>{{ t('aboutDesc') }}</p>
      </div>
    </section>

    <!-- Our Story -->
    <section class="story-section" ref="storyRef">
      <div class="section-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-purple)' }"></div>
      <div class="section-overlay"></div>
      <div class="section-content" :class="{ visible: storyVisible }">
        <h2>{{ t('ourStory') }}</h2>
        <div class="glass-card story-card">
          <p>{{ t('ourStoryContent') }}</p>
        </div>
      </div>
    </section>

    <!-- Our Values -->
    <section class="values-section" ref="valuesRef">
      <div class="section-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-art)' }"></div>
      <div class="section-overlay"></div>
      <div class="section-content" :class="{ visible: valuesVisible }">
        <h2>{{ t('ourValues') }}</h2>
        <div class="values-grid">
          <div class="value-card glass-card">
            <span>🎨</span>
            <h4>{{ t('respectIndividuality') }}</h4>
            <p>{{ t('respectDesc') }}</p>
          </div>
          <div class="value-card glass-card">
            <span>🌱</span>
            <h4>{{ t('happyGrowth') }}</h4>
            <p>{{ t('happyDesc') }}</p>
          </div>
          <div class="value-card glass-card">
            <span>🔬</span>
            <h4>{{ t('scientificTeaching') }}</h4>
            <p>{{ t('scientificDesc') }}</p>
          </div>
          <div class="value-card glass-card">
            <span>🏆</span>
            <h4>{{ t('resultOriented') }}</h4>
            <p>{{ t('resultDesc') }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Teaching Environment -->
    <section class="env-section" ref="envRef">
      <div class="section-bg" :style="{ backgroundImage: 'var(--asset-bg-section-art)' }"></div>
      <div class="section-overlay"></div>
      <div class="section-content" :class="{ visible: envVisible }">
        <h2>{{ t('teachingEnvironment') }}</h2>
        <div class="glass-card env-card">
          <p>{{ t('teachingEnvDesc') }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useLangStore } from '@/store/lang'

const langStore = useLangStore()
const { t } = langStore

const storyRef = ref(null)
const valuesRef = ref(null)
const envRef = ref(null)
const storyVisible = ref(false)
const valuesVisible = ref(false)
const envVisible = ref(false)

onMounted(() => {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        if (entry.target === storyRef.value) storyVisible.value = true
        if (entry.target === valuesRef.value) valuesVisible.value = true
        if (entry.target === envRef.value) envVisible.value = true
      }
    })
  }, { threshold: 0.15 })

  if (storyRef.value) observer.observe(storyRef.value)
  if (valuesRef.value) observer.observe(valuesRef.value)
  if (envRef.value) observer.observe(envRef.value)
})
</script>

<style scoped>
.about-page { background: #0d0d1a; }

.about-hero {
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

section {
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
  position: relative; z-index: 1; max-width: 1100px; margin: 0 auto;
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

.glass-card {
  background: rgba(255,255,255,0.12);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.2);
  border-radius: 20px;
  padding: 32px;
  color: #fff;
}

.values-grid {
  display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px;
}
.value-card {
  text-align: center; transition: all 0.4s;
}
.value-card:hover {
  transform: translateY(-8px);
  background: rgba(255,255,255,0.22);
  box-shadow: 0 16px 40px rgba(0,0,0,0.2);
}
.value-card span {
  font-size: 48px; display: block; margin-bottom: 16px;
}
.value-card h4 {
  font-size: 20px; margin-bottom: 10px; font-weight: 600;
}
.value-card p {
  font-size: 14px; opacity: 0.8; line-height: 1.8;
}

.story-card p, .env-card p {
  font-size: 16px; line-height: 2; opacity: 0.9;
  text-align: center; max-width: 800px; margin: 0 auto;
}

@media (max-width: 768px) {
  .about-hero { height: 40vh; min-height: 280px; }
  .hero-content h1 { font-size: 32px; }
  .values-grid { grid-template-columns: 1fr; }
  section { padding: 60px 20px; }
  .section-content h2 { font-size: 28px; }
}
</style>

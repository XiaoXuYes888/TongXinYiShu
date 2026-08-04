<template>
  <div class="feedback-page">
    <!-- Hero Section -->
    <section class="feedback-hero">
      <div class="hero-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-workshop)' }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('feedbackTitle') }}</h1>
        <p>{{ t('feedbackDesc') }}</p>
      </div>
    </section>

    <!-- Content Section -->
    <section class="feedback-content" ref="contentRef">
      <div class="section-bg" :style="{ backgroundImage: 'var(--asset-bg-hero-art)' }"></div>
      <div class="section-overlay"></div>
      <div class="content-inner" :class="{ visible: contentVisible }">
        <div class="content-grid">
          <!-- Feedback Form -->
          <div class="glass-card form-card">
            <h2>{{ t('submitFeedback') }}</h2>
            <el-form :model="form" label-position="top" size="large">
              <el-form-item :label="t('yourName')">
                <el-input v-model="form.name" :placeholder="t('yourName')" />
              </el-form-item>
              <el-form-item :label="t('contactPhone')">
                <el-input v-model="form.phone" :placeholder="t('contactPhone')" />
              </el-form-item>
              <el-form-item :label="t('feedbackType')">
                <el-select v-model="form.feedback_type" :placeholder="t('feedbackType')" style="width: 100%">
                  <el-option :label="t('fbCourse')" value="course" />
                  <el-option :label="t('fbTeaching')" value="teaching" />
                  <el-option :label="t('fbEnvironment')" value="environment" />
                  <el-option :label="t('fbService')" value="service" />
                  <el-option :label="t('fbOther')" value="other" />
                </el-select>
              </el-form-item>
              <el-form-item :label="t('feedbackContent')">
                <el-input v-model="form.content" type="textarea" :rows="5" :placeholder="t('feedbackContent')" />
              </el-form-item>
              <el-form-item>
                <el-button type="primary" size="large" :loading="loading" @click="handleSubmit">{{ t('submitFeedback') }}</el-button>
              </el-form-item>
            </el-form>
          </div>

          <!-- Contact Info -->
          <div class="contact-column">
            <div class="glass-card contact-card">
              <h2>{{ t('contactInfo') }}</h2>
              <div class="contact-item">
                <span class="contact-icon">📞</span>
                <div>
                 <p class="contact-label">{{ t('customerService') }}</p>
                  <p class="contact-value">{{ siteStore.config.customer_service_phone }}</p>
               </div>
             </div>
             <div class="contact-item">
               <span class="contact-icon">📧</span>
               <div>
                 <p class="contact-label">{{ t('email') }}</p>
                  <p class="contact-value">{{ siteStore.config.customer_service_email }}</p>
               </div>
             </div>
             <div class="contact-item">
               <span class="contact-icon">📍</span>
               <div>
                 <p class="contact-label">{{ t('address') }}</p>
                  <p class="contact-value">{{ langStore.lang === 'zh' ? siteStore.config.address : siteStore.config.address_en }}</p>
               </div>
             </div>
             <div class="contact-item">
               <span class="contact-icon">🕐</span>
               <div>
                 <p class="contact-label">{{ t('workTime') }}</p>
                  <p class="contact-value">{{ langStore.lang === 'zh' ? siteStore.config.work_hours : siteStore.config.work_hours_en }}</p>
               </div>
             </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { submitFeedback } from '@/api/auth'
import { ElMessage } from 'element-plus'
import { useLangStore } from '@/store/lang'
import { useSiteStore } from '@/store/site'

const loading = ref(false)
const langStore = useLangStore()
const siteStore = useSiteStore()
const { t } = langStore
const form = reactive({ name: '', phone: '', feedback_type: 'other', content: '' })

const contentRef = ref(null)
const contentVisible = ref(false)

async function handleSubmit() {
  if (!form.name || !form.content) {
    ElMessage.warning(t('fillRequired'))
    return
  }
  loading.value = true
  try {
    await submitFeedback(form)
    ElMessage.success(t('feedbackSuccess'))
    form.name = ''
    form.phone = ''
    form.feedback_type = 'other'
    form.content = ''
  } catch (e) { /* handled */ }
  finally { loading.value = false }
}

onMounted(() => {
  siteStore.fetchConfig()
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        contentVisible.value = true
      }
    })
  }, { threshold: 0.1 })

  if (contentRef.value) observer.observe(contentRef.value)
})
</script>

<style scoped>
.feedback-page { background: #0d0d1a; }

.feedback-hero {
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

.feedback-content {
  position: relative; overflow: hidden; padding: 80px 24px;
}
.section-bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
}
.section-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.92) 0%, rgba(118,75,162,0.92) 100%);
}
.content-inner {
  position: relative; z-index: 1; max-width: 1100px; margin: 0 auto;
  opacity: 0; transform: translateY(40px);
  transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}
.content-inner.visible {
  opacity: 1; transform: translateY(0);
}

.content-grid {
  display: grid; grid-template-columns: 2fr 1fr; gap: 28px;
}

.glass-card {
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 20px;
  padding: 32px;
  color: #fff;
}

.form-card h2, .contact-card h2 {
  font-size: 24px; margin-bottom: 24px; font-weight: 300;
  letter-spacing: 1px;
}

.form-card :deep(.el-form-item__label) {
  color: rgba(255,255,255,0.8) !important;
  font-size: 14px;
}
.form-card :deep(.el-input__wrapper),
.form-card :deep(.el-textarea__inner) {
  background: rgba(255,255,255,0.08) !important;
  border: 1px solid rgba(255,255,255,0.12) !important;
  box-shadow: none !important;
  color: #fff !important;
  border-radius: 12px;
}
.form-card :deep(.el-input__wrapper:hover),
.form-card :deep(.el-textarea__inner:hover) {
  border-color: rgba(102,126,234,0.5) !important;
}
.form-card :deep(.el-input__wrapper.is-focus),
.form-card :deep(.el-textarea__inner:focus) {
  border-color: #667eea !important;
  box-shadow: 0 0 0 2px rgba(102,126,234,0.2) !important;
}
.form-card :deep(.el-input__inner) {
  color: #fff !important;
}
.form-card :deep(.el-input__inner::placeholder) {
  color: rgba(255,255,255,0.3) !important;
}
.form-card :deep(.el-select .el-input__wrapper) {
  background: rgba(255,255,255,0.08) !important;
}
.form-card :deep(.el-button--primary) {
  background: linear-gradient(135deg, #667eea, #764ba2);
  border: none; width: 100%;
  font-size: 16px; padding: 14px 0; height: auto;
  border-radius: 12px;
  letter-spacing: 2px;
}
.form-card :deep(.el-button--primary:hover) {
  opacity: 0.9;
}

.contact-column {
  display: flex; flex-direction: column;
}
.contact-card {
  height: 100%;
}
.contact-item {
  display: flex; align-items: flex-start; gap: 14px;
  padding: 16px 0;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}
.contact-item:last-child { border-bottom: none; }
.contact-icon {
  font-size: 24px; flex-shrink: 0; margin-top: 2px;
}
.contact-label {
  font-size: 12px; color: rgba(255,255,255,0.5); margin-bottom: 4px;
}
.contact-value {
  font-size: 15px; color: #fff; font-weight: 500;
}

@media (max-width: 768px) {
  .feedback-hero { height: 35vh; min-height: 250px; }
  .hero-content h1 { font-size: 32px; }
  .content-grid { grid-template-columns: 1fr; }
  .feedback-content { padding: 40px 16px; }
  .glass-card { padding: 24px; }
}
</style>

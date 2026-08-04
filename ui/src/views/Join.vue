<template>
  <div class="join-page">
    <!-- 顶部横幅 -->
    <section class="hero-section">
      <div class="hero-bg" :style="{ backgroundImage: siteStore.asset('bg.hero.kids') }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('joinTitle') }}</h1>
        <p>{{ t('joinDesc') }}</p>
      </div>
    </section>

    <!-- 为什么选择我们 -->
    <section class="benefits-section">
      <div class="section-bg" style="background-image:var(--asset-bg-hero-art)"></div>
      <div class="section-overlay"></div>
      <div class="section-inner">
        <h2 class="section-title">{{ t('whyChooseUs') }}</h2>
        <div class="benefits-grid">
          <div class="benefit-card">
            <span class="benefit-icon">🎨</span>
            <h4>{{ t('creativeEnv') }}</h4>
            <p>{{ t('creativeEnvDesc') }}</p>
          </div>
          <div class="benefit-card">
            <span class="benefit-icon">📚</span>
            <h4>{{ t('trainingSystem') }}</h4>
            <p>{{ t('trainingDesc') }}</p>
          </div>
          <div class="benefit-card">
            <span class="benefit-icon">💰</span>
            <h4>{{ t('competitiveSalary') }}</h4>
            <p>{{ t('salaryDesc') }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 在招岗位列表 -->
    <section class="jobs-section">
      <div class="section-bg" style="background-image:var(--asset-bg-cta-purple)"></div>
      <div class="section-overlay"></div>
      <div class="section-inner">
        <h2 class="section-title">{{ t('openPositions') }}</h2>

        <div v-if="loading" class="loading-box">
          <el-icon class="is-loading" :size="32"><Loading /></el-icon>
          <p>加载中...</p>
        </div>

        <div v-else-if="jobs.length === 0" class="empty-box">
          <p>{{ t('noPositions') }}</p>
        </div>

        <div v-else class="jobs-list">
          <div
            v-for="job in jobs"
            :key="job.id"
            class="job-card"
            :class="{ 'job-card-expanded': expandedId === job.id }"
          >
            <!-- 卡片头部 -->
            <div class="job-header" @click="toggleExpand(job.id)">
              <div class="job-header-left">
                <h4>{{ job.title }}</h4>
                <div class="job-meta">
                  <span class="job-tag type-tag" :class="'type-' + job.job_type">
                    {{ getJobTypeLabel(job.job_type) }}
                  </span>
                  <span v-if="job.is_urgent" class="job-tag urgent-tag">{{ t('urgent') }}</span>
                  <span class="job-meta-item" v-if="job.salary_range">💰 {{ job.salary_range }}</span>
                  <span class="job-meta-item" v-if="job.location">📍 {{ job.location }}</span>
                </div>
              </div>
              <span class="expand-icon" :class="{ rotated: expandedId === job.id }">▼</span>
            </div>

            <!-- 展开详情 -->
            <transition name="expand">
              <div v-if="expandedId === job.id" class="job-detail">
                <div class="detail-section">
                  <h5>📝 {{ t('department') }}</h5>
                  <p>{{ job.department || '-' }}</p>
                </div>
                <div class="detail-section">
                  <h5>📋 {{ langStore.lang === 'zh' ? '岗位描述' : 'Description' }}</h5>
                  <p>{{ job.description }}</p>
                </div>
                <div class="detail-section" v-if="job.requirements_list && job.requirements_list.length">
                  <h5>✅ {{ t('requirements') }}</h5>
                  <ul>
                    <li v-for="(req, i) in job.requirements_list" :key="i">{{ req }}</li>
                  </ul>
                </div>
                <div class="detail-section" v-if="job.benefits_list && job.benefits_list.length">
                  <h5>🎁 {{ t('benefitsText') }}</h5>
                  <ul>
                    <li v-for="(ben, i) in job.benefits_list" :key="i">{{ ben }}</li>
                  </ul>
                </div>
                <div class="job-footer">
                  <span class="publish-date">{{ t('publishedAt') }}：{{ formatDate(job.published_at) }}</span>
                  <a :href="'mailto:' + job.contact_email + '?subject=' + encodeURIComponent(langStore.lang === 'zh' ? '应聘：' : 'Apply: ') + job.title" class="apply-btn">
                    📧 {{ t('sendResume') }}
                  </a>
                </div>
              </div>
            </transition>
          </div>
        </div>
      </div>
    </section>

    <!-- 底部CTA -->
    <section class="cta-section">
      <div class="cta-bg" style="background-image:var(--asset-bg-hero-purple)"></div>
      <div class="cta-overlay"></div>
      <div class="cta-content">
        <h2>{{ t('sendResume') }}</h2>
        <p>{{ t('sendResumeTo') }} <strong>{{ siteStore.config.recruitment_email }}</strong>，{{ t('replyInDays') }}</p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Loading } from '@element-plus/icons-vue'
import { useLangStore } from '@/store/lang'
import request from '@/utils/request'
import { useSiteStore } from '@/store/site'

const langStore = useLangStore()
const { t } = langStore
const siteStore = useSiteStore()

const jobs = ref([])
const loading = ref(false)
const expandedId = ref(null)

function toggleExpand(id) {
  expandedId.value = expandedId.value === id ? null : id
}

function getJobTypeLabel(type) {
  const map = {
    full_time: t('jobTypeFullTime'),
    part_time: t('jobTypePartTime'),
    intern: t('jobTypeIntern'),
  }
  return map[type] || type
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0')
}

async function fetchJobs() {
  loading.value = true
  try {
    const data = await request.get('/jobs/list/')
    jobs.value = data.results || data
  } catch (e) {
    console.error('Failed to load jobs:', e)
  } finally {
    loading.value = false
  }
}

onMounted(fetchJobs)
</script>

<style scoped>
.join-page { background: #0d0d1a; }
.hero-section {
  position: relative; height: 60vh; min-height: 400px;
  display: flex; align-items: center; justify-content: center; overflow: hidden;
}
.hero-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.hero-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(102,126,234,0.82) 0%, rgba(118,75,162,0.82) 100%); }
.hero-content { position: relative; z-index: 1; text-align: center; color: #fff; padding: 0 24px; }
.hero-content h1 { font-size: 48px; font-weight: 300; letter-spacing: 3px; margin-bottom: 16px; }
.hero-content p { font-size: 18px; opacity: 0.9; max-width: 600px; margin: 0 auto; }

.benefits-section, .jobs-section { position: relative; padding: 100px 24px; overflow: hidden; }
.section-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.section-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(13,13,26,0.92) 0%, rgba(30,20,60,0.92) 100%); }
.section-inner { position: relative; z-index: 1; max-width: 900px; margin: 0 auto; }
.section-title { text-align: center; font-size: 36px; color: #fff; font-weight: 300; letter-spacing: 2px; margin-bottom: 60px; }

.benefits-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; }
.benefit-card {
  background: rgba(255,255,255,0.08); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.12); border-radius: 20px; padding: 40px 28px;
  text-align: center; transition: all 0.4s;
}
.benefit-card:hover { background: rgba(255,255,255,0.14); transform: translateY(-8px); box-shadow: 0 20px 50px rgba(102,126,234,0.25); }
.benefit-icon { font-size: 48px; display: block; margin-bottom: 20px; }
.benefit-card h4 { font-size: 18px; color: #fff; margin-bottom: 12px; font-weight: 600; }
.benefit-card p { font-size: 14px; color: rgba(255,255,255,0.65); line-height: 1.8; }

/* Jobs list */
.loading-box, .empty-box { text-align: center; padding: 60px 0; color: rgba(255,255,255,0.5); }
.loading-box p { margin-top: 16px; }

.jobs-list { display: flex; flex-direction: column; gap: 16px; }

.job-card {
  background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10);
  border-radius: 16px; overflow: hidden; transition: all 0.3s;
}
.job-card:hover { background: rgba(255,255,255,0.10); border-color: rgba(255,255,255,0.18); }
.job-card-expanded { background: rgba(255,255,255,0.10); border-color: rgba(102,126,234,0.4); }

.job-header {
  display: flex; justify-content: space-between; align-items: center;
  padding: 24px 28px; cursor: pointer; transition: background 0.2s;
}
.job-header:hover { background: rgba(255,255,255,0.04); }

.job-header-left h4 { font-size: 18px; color: #fff; font-weight: 600; margin-bottom: 10px; }

.job-meta { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }

.job-tag {
  display: inline-block; padding: 3px 12px; border-radius: 12px;
  font-size: 12px; font-weight: 600; letter-spacing: 0.5px;
}
.type-tag { background: rgba(102,126,234,0.25); color: #a5b4fc; }
.type-part_time { background: rgba(16,185,129,0.2); color: #6ee7b7; }
.type-intern { background: rgba(251,191,36,0.2); color: #fcd34d; }
.urgent-tag { background: rgba(239,68,68,0.25); color: #fca5a5; }

.job-meta-item { font-size: 13px; color: rgba(255,255,255,0.55); }

.expand-icon {
  color: rgba(255,255,255,0.4); font-size: 14px; transition: transform 0.3s; flex-shrink: 0; margin-left: 16px;
}
.expand-icon.rotated { transform: rotate(180deg); }

/* Detail */
.job-detail { padding: 0 28px 28px; border-top: 1px solid rgba(255,255,255,0.08); }

.detail-section { margin-top: 20px; }
.detail-section h5 { font-size: 15px; color: rgba(255,255,255,0.8); margin-bottom: 10px; font-weight: 600; }
.detail-section p { font-size: 14px; color: rgba(255,255,255,0.6); line-height: 1.8; }

.detail-section ul { list-style: none; padding: 0; }
.detail-section ul li {
  position: relative; padding-left: 20px; font-size: 14px; color: rgba(255,255,255,0.6); line-height: 2;
}
.detail-section ul li::before {
  content: '•'; position: absolute; left: 4px; color: #667eea; font-weight: bold;
}

.job-footer {
  display: flex; justify-content: space-between; align-items: center;
  margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.06);
}
.publish-date { font-size: 13px; color: rgba(255,255,255,0.35); }

.apply-btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 10px 28px; border-radius: 24px; font-size: 14px; font-weight: 600;
  background: linear-gradient(135deg, #667eea, #764ba2); color: #fff;
  text-decoration: none; transition: all 0.3s; border: none;
}
.apply-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(102,126,234,0.4); }

/* CTA */
.cta-section { position: relative; padding: 120px 24px; text-align: center; overflow: hidden; }
.cta-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.cta-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(102,126,234,0.85) 0%, rgba(118,75,162,0.85) 100%); }
.cta-content { position: relative; z-index: 1; max-width: 600px; margin: 0 auto; }
.cta-content h2 { font-size: 36px; color: #fff; margin-bottom: 20px; font-weight: 300; }
.cta-content p { font-size: 17px; color: rgba(255,255,255,0.85); line-height: 1.8; }
.cta-content strong { color: #ffeaa7; font-weight: 600; }

/* Expand transition */
.expand-enter-active, .expand-leave-active { transition: all 0.3s ease; overflow: hidden; }
.expand-enter-from, .expand-leave-to { opacity: 0; max-height: 0; }
.expand-enter-to, .expand-leave-from { opacity: 1; max-height: 1000px; }

@media (max-width: 768px) {
  .hero-content h1 { font-size: 32px; }
  .benefits-grid { grid-template-columns: 1fr; }
  .job-header { flex-direction: column; align-items: flex-start; gap: 12px; }
  .job-footer { flex-direction: column; gap: 16px; }
}
</style>

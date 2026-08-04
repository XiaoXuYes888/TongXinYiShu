<template>
  <div class="vip-page">
    <!-- 顶部横幅 -->
    <div class="vip-banner">
      <div class="vip-banner-content">
        <div class="vip-badge-large">
          <svg viewBox="0 0 40 40" width="48" height="48">
            <polygon points="20,2 25,14 38,16 29,25 31,38 20,32 9,38 11,25 2,16 15,14" :fill="isVip ? '#FFD700' : '#999'" stroke="#fff" stroke-width="1"/>
            <text x="20" y="24" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">VIP</text>
          </svg>
        </div>
        <h1 class="vip-title">{{ isVip ? t('vipMemberTitle') : t('vipTitle') }}</h1>
        <p class="vip-subtitle">{{ isVip ? t('vipMemberSubtitle') : t('vipSubtitle') }}</p>
      </div>
    </div>

    <!-- VIP特权 -->
    <div class="vip-section">
      <h2 class="section-title">{{ t('vipBenefits') }}</h2>
      <div class="benefits-grid">
        <div class="benefit-card" v-for="(benefit, index) in benefits" :key="index">
          <div class="benefit-icon">{{ benefit.icon }}</div>
          <h3>{{ benefit.title }}</h3>
          <p>{{ benefit.desc }}</p>
        </div>
      </div>
    </div>

    <!-- 会员折扣 -->
    <div class="vip-section discount-section">
      <h2 class="section-title">{{ t('vipDiscountTitle') }}</h2>
      <div class="discount-cards">
        <div class="discount-card">
          <div class="discount-badge">8.5折</div>
          <h3>{{ t('vipCourseDiscount') }}</h3>
          <p>{{ t('vipCourseDiscountDesc') }}</p>
        </div>
        <div class="discount-card highlight">
          <div class="discount-badge">免费</div>
          <h3>{{ t('vipNutritiousMeal') }}</h3>
          <p>{{ t('vipNutritiousMealDesc') }}</p>
        </div>
        <div class="discount-card">
          <div class="discount-badge">优先</div>
          <h3>{{ t('vipPriority') }}</h3>
          <p>{{ t('vipPriorityDesc') }}</p>
        </div>
      </div>
    </div>

    <!-- 营养餐介绍 -->
    <div class="vip-section meal-section">
      <h2 class="section-title">🍱 {{ t('vipMealTitle') }}</h2>
      <p class="section-desc">{{ t('vipMealDesc') }}</p>
      <div class="meal-features">
        <div class="meal-feature" v-for="(meal, index) in mealFeatures" :key="index">
          <span class="meal-icon">{{ meal.icon }}</span>
          <div>
            <h4>{{ meal.title }}</h4>
            <p>{{ meal.desc }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- CTA -->
    <div class="vip-cta" v-if="!isVip">
      <div class="cta-content">
        <h2>{{ t('vipCtaTitle') }}</h2>
        <p>{{ t('vipCtaDesc') }}</p>
        <el-button type="primary" size="large" round class="cta-btn" @click="handleActivate">
          👑 {{ t('vipActivate') }}
        </el-button>
        <p class="cta-note">{{ t('vipCtaNote') }}</p>
      </div>
    </div>

    <!-- 已是VIP -->
    <div class="vip-active-status" v-else>
      <div class="active-content">
        <div class="active-icon">👑</div>
        <h2>{{ t('vipActiveTitle') }}</h2>
        <p v-if="vipExpiresAt">{{ t('vipExpires') }}: {{ formatDate(vipExpiresAt) }}</p>
        <el-button type="primary" size="large" round class="cta-btn" @click="handleRenew">
          🔄 {{ t('vipRenew') }}
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useLangStore } from '@/store/lang'
import { useUserStore } from '@/store/user'
import { ElMessage, ElMessageBox } from 'element-plus'

const langStore = useLangStore()
const userStore = useUserStore()
const t = langStore.t

const isVip = computed(() => userStore.userInfo?.profile?.is_vip || false)
const vipExpiresAt = computed(() => userStore.userInfo?.profile?.vip_expires_at || null)

const benefits = computed(() => {
  if (langStore.lang === 'zh') {
    return [
      { icon: '💰', title: '会员折扣', desc: '所有课程享受VIP专属折扣，省钱更省心' },
      { icon: '🍱', title: '营养餐提供', desc: '上课期间免费提供专业营养师搭配的儿童营养餐' },
      { icon: '⭐', title: '优先报名', desc: '热门课程优先报名，不再错过心仪课程' },
      { icon: '🎨', title: '专属活动', desc: 'VIP会员专属艺术活动，拓展孩子视野' },
    ]
  }
  return [
    { icon: '💰', title: 'Member Discount', desc: 'Exclusive VIP discounts on all courses' },
    { icon: '🍱', title: 'Nutritious Meals', desc: 'Free nutritious meals designed by professional nutritionists' },
    { icon: '⭐', title: 'Priority Enrollment', desc: 'Priority registration for popular courses' },
    { icon: '🎨', title: 'Exclusive Events', desc: 'VIP-only art events to broaden horizons' },
  ]
})

const mealFeatures = computed(() => {
  if (langStore.lang === 'zh') {
    return [
      { icon: '🥗', title: '营养均衡', desc: '专业营养师根据儿童成长需求精心搭配' },
      { icon: '🥛', title: '新鲜食材', desc: '每日新鲜采购，保证食品安全与品质' },
      { icon: '🍱', title: '丰富多样', desc: '每周更新菜单，兼顾美味与营养' },
      { icon: '❤️', title: '过敏关怀', desc: '关注每个孩子的饮食禁忌和过敏源' },
    ]
  }
  return [
    { icon: '🥗', title: 'Balanced Nutrition', desc: 'Carefully designed by professional nutritionists' },
    { icon: '🥛', title: 'Fresh Ingredients', desc: 'Daily fresh purchases for safety and quality' },
    { icon: '🍱', title: 'Rich Variety', desc: 'Weekly updated menu combining taste and nutrition' },
    { icon: '❤️', title: 'Allergy Care', desc: 'Attention to each child\'s dietary restrictions' },
  ]
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
}

function handleActivate() {
  if (!userStore.isLoggedIn) {
    ElMessage.warning(langStore.lang === 'zh' ? '请先登录后再充值VIP' : 'Please login first')
    return
  }
  ElMessageBox.alert(
    langStore.lang === 'zh'
      ? 'VIP充值功能即将上线，敬请期待！'
      : 'VIP activation is coming soon, stay tuned!',
    langStore.lang === 'zh' ? '温馨提示' : 'Notice',
    { confirmButtonText: langStore.lang === 'zh' ? '知道了' : 'OK', type: 'info' }
  )
}

function handleRenew() {
  ElMessageBox.alert(
    langStore.lang === 'zh'
      ? 'VIP续费功能即将上线，敬请期待！'
      : 'VIP renewal is coming soon, stay tuned!',
    langStore.lang === 'zh' ? '温馨提示' : 'Notice',
    { confirmButtonText: langStore.lang === 'zh' ? '知道了' : 'OK', type: 'info' }
  )
}
</script>

<style scoped>
.vip-page {
  min-height: 100vh;
  background: #f8f9fa;
  padding-bottom: 40px;
}

.vip-banner {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 80px 24px 60px;
  text-align: center;
  color: #fff;
}

.vip-banner-content {
  max-width: 600px;
  margin: 0 auto;
}

.vip-badge-large {
  margin-bottom: 20px;
  filter: drop-shadow(0 4px 12px rgba(0,0,0,0.3));
}

.vip-title {
  font-size: 36px;
  font-weight: 800;
  margin-bottom: 12px;
  text-shadow: 0 2px 8px rgba(0,0,0,0.2);
}

.vip-subtitle {
  font-size: 16px;
  opacity: 0.9;
  line-height: 1.6;
}

.vip-section {
  max-width: 960px;
  margin: -30px auto 0;
  padding: 40px 24px;
  position: relative;
  z-index: 1;
}

.section-title {
  text-align: center;
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 32px;
  color: #333;
}

.section-desc {
  text-align: center;
  color: #666;
  font-size: 15px;
  line-height: 1.8;
  margin-bottom: 28px;
}

.benefits-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.benefit-card {
  background: #fff;
  border-radius: 16px;
  padding: 28px 20px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0,0,0,0.06);
  transition: transform 0.3s, box-shadow 0.3s;
}

.benefit-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 30px rgba(0,0,0,0.1);
}

.benefit-icon {
  font-size: 40px;
  margin-bottom: 16px;
}

.benefit-card h3 {
  font-size: 17px;
  font-weight: 600;
  color: #333;
  margin-bottom: 8px;
}

.benefit-card p {
  font-size: 13px;
  color: #888;
  line-height: 1.6;
}

.discount-section {
  padding-top: 20px;
}

.discount-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
}

.discount-card {
  background: #fff;
  border-radius: 16px;
  padding: 28px 24px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0,0,0,0.06);
  transition: transform 0.3s, box-shadow 0.3s;
  border: 2px solid transparent;
}

.discount-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 30px rgba(0,0,0,0.1);
}

.discount-card.highlight {
  border-color: #FFD700;
  background: linear-gradient(135deg, #fffef5 0%, #fff9e0 100%);
}

.discount-badge {
  display: inline-block;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: #fff;
  padding: 6px 20px;
  border-radius: 20px;
  font-size: 18px;
  font-weight: 800;
  margin-bottom: 16px;
}

.discount-card.highlight .discount-badge {
  background: linear-gradient(135deg, #FFD700, #FFA500);
}

.discount-card h3 {
  font-size: 17px;
  font-weight: 600;
  color: #333;
  margin-bottom: 8px;
}

.discount-card p {
  font-size: 13px;
  color: #888;
  line-height: 1.6;
}

.meal-section {
  background: #fff;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.06);
  margin: 0 auto 0;
  padding: 40px 32px;
}

.meal-features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 24px;
}

.meal-feature {
  display: flex;
  gap: 14px;
  align-items: flex-start;
}

.meal-icon {
  font-size: 32px;
  flex-shrink: 0;
}

.meal-feature h4 {
  font-size: 15px;
  font-weight: 600;
  color: #333;
  margin-bottom: 4px;
}

.meal-feature p {
  font-size: 13px;
  color: #888;
  line-height: 1.5;
}

.vip-cta {
  max-width: 960px;
  margin: 40px auto 80px;
  padding: 0 24px;
}

.cta-content {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  padding: 48px 32px;
  text-align: center;
  color: #fff;
}

.cta-content h2 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 12px;
}

.cta-content p {
  font-size: 15px;
  opacity: 0.9;
  margin-bottom: 24px;
}

.cta-btn {
  font-size: 16px !important;
  padding: 12px 40px !important;
  height: auto !important;
  background: linear-gradient(135deg, #FFD700, #FFA500) !important;
  border: none !important;
  color: #333 !important;
  font-weight: 700 !important;
}

.cta-note {
  font-size: 12px;
  opacity: 0.6;
  margin-top: 16px;
  margin-bottom: 0;
}

.vip-active-status {
  max-width: 960px;
  margin: 40px auto 80px;
  padding: 0 24px;
}

.active-content {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  border-radius: 20px;
  padding: 48px 32px;
  text-align: center;
  color: #333;
}

.active-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.active-content h2 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 8px;
}

.active-content p {
  font-size: 15px;
  margin-bottom: 24px;
  opacity: 0.8;
}

@media (max-width: 768px) {
  .vip-title {
    font-size: 26px;
  }
  .vip-banner {
    padding: 60px 16px 40px;
  }
  .vip-section {
    padding: 28px 16px;
  }
  .benefits-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
  .discount-cards {
    grid-template-columns: 1fr;
  }
  .meal-features {
    grid-template-columns: 1fr;
  }
}
</style>

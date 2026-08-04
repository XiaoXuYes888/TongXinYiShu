<template>
  <el-container class="main-layout">
    <el-header class="header" :class="headerClasses">
      <div class="header-inner">
       <div class="logo" @click="router.push('/')">
          <img v-if="siteStore.config.logo_url" :src="siteStore.config.logo_url" alt="logo" class="logo-img" />
          <span v-else class="logo-icon">🎨</span>
         <h1>{{ t('siteName') }}</h1>
       </div>
        <el-menu mode="horizontal" :default-active="route.path" :ellipsis="false" router class="nav-menu">
          <el-menu-item index="/">{{ t('home') }}</el-menu-item>
          <el-menu-item index="/about">{{ t('about') }}</el-menu-item>
          <el-menu-item index="/teachers">{{ t('teachers') }}</el-menu-item>
          <el-menu-item index="/gallery">{{ t('gallery') }}</el-menu-item>
          <el-menu-item index="/courses">{{ t('courses') }}</el-menu-item>
          <el-menu-item index="/join">{{ t('join') }}</el-menu-item>
          <el-menu-item index="/feedback">{{ t('feedback') }}</el-menu-item>
        </el-menu>
        <div class="header-actions">
          <!-- VIP 图标 -->
          <el-tooltip :content="isVip ? t('vipActive') : t('vipActivate')">
            <span class="vip-icon-btn" :class="{ 'vip-active': isVip }" @click="router.push('/vip')">
              <svg viewBox="0 0 24 24" width="22" height="22">
                <polygon points="12,2 15,9 22,10 17,15 18,22 12,19 6,22 7,15 2,10 9,9" :fill="isVip ? '#FFD700' : '#999'" stroke="#666" stroke-width="0.5"/>
                <text x="12" y="15" text-anchor="middle" font-size="6" font-weight="bold" :fill="isVip ? '#333' : '#fff'">VIP</text>
              </svg>
            </span>
          </el-tooltip>
          <el-tooltip :content="langStore.lang === 'zh' ? 'Switch to English' : '切换为中文'">
            <span class="toggle-btn lang-btn" @click="langStore.toggleLang()">
              <span class="lang-icon">{{ langStore.lang === 'zh' ? 'EN' : '中' }}</span>
            </span>
          </el-tooltip>
          <el-tooltip :content="themeStore.theme === 'light' ? t('themeDark') : t('themeLight')">
            <span class="toggle-btn" @click="themeStore.toggleTheme()">
              <el-icon v-if="themeStore.theme === 'light'"><Moon /></el-icon>
              <el-icon v-else><Sunny /></el-icon>
            </span>
          </el-tooltip>
          <template v-if="userStore.isLoggedIn">
            <el-dropdown @command="handleCommand">
              <span class="user-name">
                <el-avatar :size="30" class="user-avatar">{{ avatarText }}</el-avatar>
                <span class="username-text">{{ userStore.userInfo?.username || '' }}</span>
                <el-icon><ArrowDown /></el-icon>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="profile">👤 {{ t('profile') }}</el-dropdown-item>
                  <el-dropdown-item command="my-courses">📚 {{ t('myCourses') }}</el-dropdown-item>
                  <el-dropdown-item command="vip">👑 {{ t('vipTitle') }}</el-dropdown-item>
                  <el-dropdown-item command="change-password">🔐 {{ t('changePassword') }}</el-dropdown-item>
                  <el-dropdown-item divided command="logout">👋 {{ t('logout') }}</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button round class="nav-btn-login" @click="router.push('/login')">{{ t('login') }}</el-button>
            <el-button round class="nav-btn-register" @click="router.push('/register')">{{ t('register') }}</el-button>
          </template>
        </div>
      </div>
    </el-header>
    <el-main class="main-content" :class="{ 'main-home': hasHero }">
      <router-view />
    </el-main>
    <el-footer class="footer">
      <div class="footer-inner">
        <div class="footer-columns">
          <div class="footer-col">
           <div class="footer-brand">
              <img v-if="siteStore.config.logo_url" :src="siteStore.config.logo_url" alt="logo" class="footer-logo-img" />
              <span v-else class="logo-icon">🎨</span>
              <span>{{ t('siteName') }}</span>
            </div>
            <p class="footer-slogan">{{ t('slogan') }}</p>
          </div>
          <div class="footer-col">
            <h4>{{ t('quickLinks') }}</h4>
            <a href="/about">{{ t('about') }}</a>
            <a href="/teachers">{{ t('teachers') }}</a>
            <a href="/courses">{{ t('courses') }}</a>
            <a href="/gallery">{{ t('gallery') }}</a>
          </div>
         <div class="footer-col">
           <h4>{{ t('contactUs') }}</h4>
            <p>{{ t('customerService') }}：{{ siteStore.config.customer_service_phone }}</p>
            <p>{{ t('address') }}：{{ langStore.lang === 'zh' ? siteStore.config.address : siteStore.config.address_en }}</p>
            <p>{{ t('workTime') }}：{{ langStore.lang === 'zh' ? siteStore.config.work_hours : siteStore.config.work_hours_en }}</p>
         </div>
         <div class="footer-col">
           <h4>{{ t('followUs') }}</h4>
           <p>{{ t('scanQR') }}</p>
            <img v-if="siteStore.config.wechat_qr_url" :src="siteStore.config.wechat_qr_url" alt="微信二维码" class="qr-img" />
            <div v-else class="qr-placeholder">📷</div>
         </div>
        </div>
        <div class="footer-bottom">
          <div class="footer-links">
            <a href="/feedback">{{ t('feedback') }}</a><span class="divider">|</span>
            <a href="/join">{{ t('join') }}</a><span class="divider">|</span>
            <a href="/vip">👑 {{ t('vipTitle') }}</a><span class="divider">|</span>
            <a href="#">{{ t('privacyPolicy') }}</a>
          </div>
          <div class="footer-copy">&copy; {{ siteStore.config.copyright_text || t('siteName') }}</div>
        </div>
      </div>
    </el-footer>
  </el-container>
</template>
<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { Moon, Sunny, ArrowDown } from '@element-plus/icons-vue'
import { useThemeStore } from '@/store/theme'
import { useLangStore } from '@/store/lang'
import { useUserStore } from '@/store/user'

import { useSiteStore } from '@/store/site'

const router = useRouter()
const route = useRoute()
const themeStore = useThemeStore()
const langStore = useLangStore()
const userStore = useUserStore()
const siteStore = useSiteStore()
const t = langStore.t

const scrolled = ref(false)
// Pages that have a full-screen hero section (transparent nav)
const heroPages = ['/', '/about', '/teachers', '/gallery', '/courses', '/join', '/feedback', '/vip']
const hasHero = computed(() => heroPages.includes(route.path))

const headerClasses = computed(() => ({
  'header-home': hasHero.value,
  'header-scrolled': scrolled.value,
}))

const avatarText = computed(() => {
  const name = userStore.userInfo?.username || ''
  return name.charAt(0).toUpperCase()
})

const isVip = computed(() => userStore.userInfo?.profile?.is_vip || false)

function handleScroll() {
  scrolled.value = window.scrollY > 30
}

function handleCommand(command) {
  if (command === 'logout') {
    userStore.logout()
    router.push('/')
  } else {
    router.push('/' + command)
  }
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
  siteStore.fetchConfig()
  if (userStore.isLoggedIn && !userStore.userInfo) {
    userStore.fetchUserInfo()
  }
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>
<style scoped>
.main-layout { min-height: 100vh; display: flex; flex-direction: column; }
.header { position: fixed; top: 0; left: 0; right: 0; z-index: 100; height: 64px; background: rgba(255,255,255,0.95); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); box-shadow: 0 1px 8px rgba(0,0,0,0.06); transition: background 0.35s, box-shadow 0.35s; padding: 0; }
.header-home { background: transparent; backdrop-filter: none; -webkit-backdrop-filter: none; box-shadow: none; }
.header-home.header-scrolled { background: rgba(0,0,0,0.45); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); box-shadow: 0 2px 16px rgba(0,0,0,0.18); }
.header-home .logo h1, .header-home .nav-menu :deep(.el-menu-item), .header-home .user-name, .header-home .username-text, .header-home .el-icon, .header-home .toggle-btn { color: #fff !important; -webkit-text-fill-color: #fff !important; }
.header-home .logo h1 { background: none !important; -webkit-background-clip: unset !important; }
.header-home .nav-menu :deep(.el-menu-item) { border-bottom-color: transparent !important; }
.header-home .nav-menu :deep(.el-menu-item:hover), .header-home .nav-menu :deep(.el-menu-item.is-active) { color: rgba(255,255,255,0.95) !important; border-bottom-color: rgba(255,255,255,0.95) !important; background: transparent !important; }
.header-home .nav-btn-login { background: transparent !important; color: #fff !important; border-color: rgba(255,255,255,0.5) !important; }
.header-home .nav-btn-register { background: rgba(255,255,255,0.15) !important; color: #fff !important; border-color: rgba(255,255,255,0.4) !important; }
.header-home .user-avatar { background: rgba(255,255,255,0.25) !important; color: #fff !important; }
.header-home .toggle-btn { border-color: rgba(255,255,255,0.3) !important; }
.header-home .vip-icon-btn svg text { fill: #fff !important; }
.header-home .vip-icon-btn:not(.vip-active) svg polygon { fill: rgba(255,255,255,0.3) !important; stroke: rgba(255,255,255,0.5) !important; }
.header-home .vip-icon-btn.vip-active svg polygon { fill: #FFD700 !important; stroke: #FFA500 !important; }
.header-inner { max-width: 1280px; margin: 0 auto; display: flex; align-items: center; height: 64px; gap: 16px; }
.logo { display: flex; align-items: center; gap: 8px; cursor: pointer; flex-shrink: 0; }
.logo-icon { font-size: 28px; }
.logo-img { width: 32px; height: 32px; object-fit: contain; }
.footer-logo-img { width: 28px; height: 28px; object-fit: contain; }
.logo h1 { font-size: 20px; background: linear-gradient(135deg, #ff6b6b, #ee5a24); -webkit-background-clip: text; -webkit-text-fill-color: transparent; white-space: nowrap; transition: color 0.3s; }
.nav-menu { flex: 1; border-bottom: none !important; overflow-x: auto; background: transparent !important; }
.nav-menu :deep(.el-menu-item) { font-size: 14px; font-weight: 500; border-bottom: 3px solid transparent !important; padding: 0 12px; transition: color 0.3s, border-color 0.3s; }
.nav-menu :deep(.el-menu-item:hover), .nav-menu :deep(.el-menu-item.is-active) { color: #ff6b6b !important; border-bottom-color: #ff6b6b !important; }
.header-actions { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
.vip-icon-btn { display: inline-flex; align-items: center; justify-content: center; cursor: pointer; padding: 4px; border-radius: 50%; transition: all 0.3s; }
.vip-icon-btn:hover { transform: scale(1.15); }
.vip-icon-btn.vip-active { animation: vip-glow 2s ease-in-out infinite; }
@keyframes vip-glow { 0%, 100% { filter: drop-shadow(0 0 2px rgba(255,215,0,0.3)); } 50% { filter: drop-shadow(0 0 8px rgba(255,215,0,0.6)); } }
.toggle-btn { transition: all 0.3s; font-size: 16px; cursor: pointer; background: none; border: none; padding: 6px; display: inline-flex; align-items: center; justify-content: center; color: #666; line-height: 1; }
.toggle-btn:hover { transform: scale(1.1); }
.lang-btn { font-weight: 700; font-size: 14px; letter-spacing: -0.5px; }
.lang-icon { font-size: 13px; font-weight: 700; }
.user-name { display: flex; align-items: center; gap: 8px; cursor: pointer; font-size: 14px; color: #333; transition: color 0.3s; }
.username-text { max-width: 100px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.user-avatar { background: linear-gradient(135deg, #ff6b6b, #ee5a24); color: #fff; font-weight: bold; font-size: 14px; }
.nav-btn-login, .nav-btn-register { transition: all 0.3s; }
.main-content { flex: 1; padding: 0 0 80px 0; margin-top: 64px; }
.main-home { margin-top: 0; }
.footer { background: var(--bg-footer, #1a1a2e); color: rgba(255,255,255,0.7); padding: 48px 24px 0; height: auto; }
.footer-inner { max-width: 1280px; margin: 0 auto; }
.footer-columns { display: grid; grid-template-columns: 1.5fr 1fr 1.2fr 1fr; gap: 40px; padding-bottom: 32px; border-bottom: 1px solid rgba(255,255,255,0.08); }
.footer-col h4 { color: #fff; font-size: 16px; margin-bottom: 16px; }
.footer-col p { font-size: 14px; line-height: 2; color: rgba(255,255,255,0.5); }
.footer-col a { display: block; font-size: 14px; line-height: 2; color: rgba(255,255,255,0.5); transition: color 0.3s; }
.footer-col a:hover { color: #ff6b6b; }
.footer-brand { font-size: 20px; color: #fff; margin-bottom: 8px; display: flex; align-items: center; gap: 8px; }
.footer-slogan { font-size: 14px; color: rgba(255,255,255,0.4); line-height: 1.8; }
.qr-placeholder { width: 80px; height: 80px; background: rgba(255,255,255,0.1); border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 32px; margin-top: 8px; }
.footer-bottom { padding: 20px 0; text-align: center; }
.footer-links { display: flex; justify-content: center; gap: 12px; margin-bottom: 12px; }
.footer-links a { color: rgba(255,255,255,0.4); font-size: 13px; transition: color 0.3s; }
.footer-links a:hover { color: #ff6b6b; }
.footer-links .divider { color: rgba(255,255,255,0.15); }
.footer-copy { font-size: 12px; color: rgba(255,255,255,0.3); }
.qr-img { width: 80px; height: 80px; object-fit: contain; border-radius: 8px; margin-top: 8px; background: #fff; padding: 4px; }
.footer-icp { font-size: 12px; color: rgba(255,255,255,0.3); margin-top: 4px; }
@media (max-width: 768px) { .footer-columns { grid-template-columns: 1fr 1fr; gap: 24px; } }
@media (max-width: 480px) { .footer-columns { grid-template-columns: 1fr; } }
</style>

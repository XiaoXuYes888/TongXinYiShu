<template>
  <div class="profile-page">
    <section class="hero-section">
      <div class="hero-bg" :style="{ backgroundImage: siteStore.asset('bg.hero.kids') }"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('profileTitle') }}</h1>
        <p>{{ t('profileDesc') }}</p>
      </div>
    </section>
    <section class="content-section">
      <div class="content-bg" style="background-image:var(--asset-bg-hero-art)"></div>
      <div class="content-overlay"></div>
      <div class="content-inner">
        <el-row :gutter="28">
          <el-col :xs="24" :md="16">
            <div class="glass-card">
              <h3 class="card-title">{{ t('basicInfo') }}</h3>
              <div class="avatar-section">
                <el-avatar :size="90" class="avatar" :src="avatarUrl">{{ avatarText }}</el-avatar>
                <el-upload
                  class="avatar-uploader"
                  :show-file-list="false"
                  :before-upload="beforeAvatarUpload"
                  :http-request="handleAvatarUpload"
                  accept="image/*"
                >
                  <el-button size="small" round class="avatar-btn">{{ t('changeAvatar') }}</el-button>
                </el-upload>
              </div>
              <el-form :model="form" label-position="top" size="large">
                <el-row :gutter="16">
                  <el-col :span="12"><el-form-item :label="t('username')"><el-input v-model="form.username" disabled /></el-form-item></el-col>
                  <el-col :span="12"><el-form-item :label="t('emailLabel')"><el-input v-model="form.email" disabled /></el-form-item></el-col>
                </el-row>
                <el-row :gutter="16">
                  <el-col :span="12"><el-form-item :label="t('phone')"><el-input v-model="form.phone" :placeholder="t('inputPhone')" /></el-form-item></el-col>
                  <el-col :span="12"><el-form-item :label="t('role')"><el-input v-model="form.role" disabled /></el-form-item></el-col>
                </el-row>
                <div class="child-section">
                  <h4 class="child-section-title">{{ t('childInfo') }}</h4>
                  <el-row :gutter="16">
                    <el-col :span="12"><el-form-item :label="t('childName')"><el-input v-model="form.child_name" :placeholder="t('childNamePlaceholder')" /></el-form-item></el-col>
                    <el-col :span="12"><el-form-item :label="t('childAge')"><el-input-number v-model="form.child_age" :min="3" :max="15" style="width: 100%" /></el-form-item></el-col>
                  </el-row>
                </div>
                <el-button type="primary" round size="large" :loading="saving" @click="handleSave">{{ t('saveProfile') }}</el-button>
              </el-form>
            </div>
          </el-col>
          <el-col :xs="24" :md="8">
            <div class="glass-card sidebar-card">
              <div class="sidebar-avatar">
                <el-avatar :size="80" class="avatar" :src="avatarUrl">{{ avatarText }}</el-avatar>
              </div>
              <h4 class="sidebar-name">{{ userStore.userInfo?.username || '' }}</h4>
              <p class="sidebar-email">{{ userStore.userInfo?.email || '' }}</p>
              <div class="sidebar-divider"></div>
              <div class="quick-links">
                <el-button round class="link-btn" @click="router.push('/my-courses')">{{ t('myCourses') }}</el-button>
                <el-button round class="link-btn" @click="router.push('/change-password')">{{ t('changePassword') }}</el-button>
              </div>
            </div>
          </el-col>
        </el-row>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { updateProfile } from '@/api/auth'
import { ElMessage } from 'element-plus'
import { useLangStore } from '@/store/lang'

import { useSiteStore } from '@/store/site'
const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const siteStore = useSiteStore()
const userStore = useUserStore()
const saving = ref(false)
const avatarUrl = ref('')

const avatarText = computed(() => (userStore.userInfo?.username || 'U').charAt(0).toUpperCase())

const form = reactive({
  username: '',
  email: '',
  phone: '',
  role: '',
  child_name: '',
  child_age: null,
})

onMounted(() => {
  if (!userStore.isLoggedIn) {
    router.push('/login?redirect=/profile')
    return
  }
  loadUserInfo()
})

function loadUserInfo() {
  if (userStore.userInfo) {
    form.username = userStore.userInfo.username || ''
    form.email = userStore.userInfo.email || ''
    avatarUrl.value = userStore.userInfo.avatar || ''
    const p = userStore.userInfo.profile
    if (p) {
      form.phone = p.phone || ''
      form.child_name = p.child_name || ''
      form.child_age = p.child_age || null
      form.role = { parent: t('roleParent'), teacher: t('roleTeacher'), admin: t('roleAdmin') }[p.role] || t('roleParent')
    }
  }
}

function beforeAvatarUpload(file) {
  const isImage = file.type.startsWith('image/')
  const isLt10M = file.size / 1024 / 1024 < 10
  if (!isImage) {
    ElMessage.error(t('avatarTypeError'))
    return false
  }
  if (!isLt10M) {
    ElMessage.error(t('avatarSizeError'))
    return false
  }
  return true
}

async function handleAvatarUpload(options) {
  const formData = new FormData()
  formData.append('avatar', options.file)
  try {
    const token = localStorage.getItem('token')
    const res = await fetch('/api/auth/avatar/upload/', {
      method: 'POST',
      headers: { 'Authorization': 'Bearer ' + token },
      body: formData,
    })
    const data = await res.json()
    if (data.avatar) {
      avatarUrl.value = data.avatar
      if (userStore.userInfo) userStore.userInfo.avatar = data.avatar
      ElMessage.success(t('avatarUploaded'))
    }
  } catch (e) {
    ElMessage.error(t('avatarUploadError'))
  }
}

async function handleSave() {
  saving.value = true
  try {
    const res = await updateProfile({ phone: form.phone, child_name: form.child_name, child_age: form.child_age })
    userStore.userInfo = res
    ElMessage.success(t('profileSaved'))
  } catch (e) {}
  finally { saving.value = false }
}
</script>

<style scoped>
.profile-page { background: #0d0d1a; }

.hero-section {
  position: relative; height: 45vh; min-height: 320px;
  display: flex; align-items: center; justify-content: center;
  overflow: hidden;
}
.hero-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.hero-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(102,126,234,0.82) 0%, rgba(118,75,162,0.82) 100%); }
.hero-content { position: relative; z-index: 1; text-align: center; color: #fff; padding: 0 24px; }
.hero-content h1 { font-size: 42px; font-weight: 300; letter-spacing: 3px; margin-bottom: 12px; }
.hero-content p { font-size: 17px; opacity: 0.9; }

.content-section {
  position: relative; padding: 60px 24px 80px; overflow: hidden;
}
.content-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.content-overlay { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(13,13,26,0.95) 0%, rgba(20,15,40,0.98) 100%); }
.content-inner { position: relative; z-index: 1; max-width: 1100px; margin: 0 auto; }

.glass-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 36px 32px;
  margin-bottom: 28px;
  box-shadow: 0 12px 40px rgba(0,0,0,0.25);
}
.card-title { font-size: 20px; color: #fff; margin-bottom: 24px; font-weight: 600; }

.avatar-section {
  display: flex; align-items: center; gap: 16px;
  margin-bottom: 28px; padding: 20px;
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 16px;
}
.avatar { background: linear-gradient(135deg, #667eea, #764ba2); color: #fff; font-weight: bold; font-size: 32px; }
.avatar-btn { background: rgba(102,126,234,0.3) !important; border-color: rgba(102,126,234,0.5) !important; color: #fff !important; }

.child-section {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 24px;
}
.child-section-title { font-size: 15px; color: #ff9a9e; margin-bottom: 16px; font-weight: 600; }

.sidebar-card { text-align: center; padding: 40px 28px; }
.sidebar-avatar { margin-bottom: 16px; }
.sidebar-name { font-size: 20px; color: #fff; margin-bottom: 4px; }
.sidebar-email { font-size: 14px; color: rgba(255,255,255,0.5); margin-bottom: 12px; }
.sidebar-divider { height: 1px; background: rgba(255,255,255,0.1); margin: 20px 0; }
.quick-links { display: flex; flex-direction: column; gap: 12px; }
.link-btn { background: rgba(255,255,255,0.06) !important; border-color: rgba(255,255,255,0.15) !important; color: #fff !important; width: 100%; }

@media (max-width: 768px) {
  .hero-content h1 { font-size: 30px; }
  .content-section { padding: 32px 16px 60px; }
}
</style>

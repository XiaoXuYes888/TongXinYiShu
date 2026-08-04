<template>
  <div class="login-page">
    <div class="login-left">
      <div class="login-bg" style="background-image:var(--asset-bg-hero-art)"></div>
      <div class="login-bg-overlay"></div>
      <div class="login-bg-content">
        <h1>{{ t('siteName') }}</h1>
        <p>{{ t('slogan') }}</p>
      </div>
    </div>
    <div class="login-right">
      <div class="login-card">
        <div class="login-header">
          <span class="logo-icon">🎨</span>
          <h2>{{ t('welcomeBack') }}</h2>
          <p>{{ t('loginDesc') }}</p>
        </div>
        <el-form ref="formRef" :model="form" :rules="rules" label-position="top" size="large">
          <el-form-item :label="t('username')" prop="username">
            <el-input v-model="form.username" :placeholder="t('inputUsername')" prefix-icon="User" />
          </el-form-item>
          <el-form-item :label="t('password')" prop="password">
            <el-input v-model="form.password" type="password" :placeholder="t('inputPassword')" prefix-icon="Lock" show-password @keyup.enter="handleLogin" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" round :loading="loading" style="width: 100%" @click="handleLogin">{{ t('loginBtn') }}</el-button>
          </el-form-item>
        </el-form>
        <div v-if="showRegisterTip" class="register-tip">
          <el-alert :title="t('userNotFound')" type="warning" show-icon :closable="false">
            <template #default>
              {{ t('userNotFoundDesc') }} <router-link to="/register" class="link">{{ t('registerLink') }}</router-link>
            </template>
          </el-alert>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const route = useRoute()
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)
const showRegisterTip = ref(false)

const form = reactive({
  username: '',
  password: '',
})

const rules = {
  username: [{ required: true, message: t('inputUsername'), trigger: 'blur' }],
  password: [{ required: true, message: t('inputPassword'), trigger: 'blur' }],
}

async function handleLogin() {
  showRegisterTip.value = false
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await userStore.login(form)
    ElMessage.success(t('loginSuccess'))
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (e) {
    const data = e.response?.data
    if (data?.username) {
      showRegisterTip.value = true
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: calc(100vh - 64px);
  display: flex;
}
.login-left {
  flex: 1; position: relative; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
  min-height: 100%;
}
.login-bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
}
.login-bg-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.85) 0%, rgba(118,75,162,0.85) 100%);
}
.login-bg-content {
  position: relative; z-index: 1; text-align: center; color: #fff; padding: 40px;
}
.login-bg-content h1 { font-size: 42px; font-weight: 300; letter-spacing: 3px; margin-bottom: 16px; }
.login-bg-content p { font-size: 18px; opacity: 0.9; }
.login-right {
  flex: 1; display: flex; align-items: center; justify-content: center;
  background: #0d0d1a; padding: 40px;
}
.login-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 48px 40px;
  width: 100%;
  max-width: 420px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}
.login-header { text-align: center; margin-bottom: 32px; }
.logo-icon { font-size: 40px; }
.login-header h2 { font-size: 24px; color: #fff; margin: 12px 0 4px; }
.login-header p { color: rgba(255,255,255,0.6); font-size: 14px; }
.register-tip { margin-top: 16px; }
.register-tip .link { color: #ff9a9e; font-weight: 600; }
.link { color: #ff9a9e; font-weight: 500; }

@media (max-width: 768px) {
  .login-page { flex-direction: column; }
  .login-left { min-height: 300px; }
  .login-right { padding: 24px; }
}
</style>
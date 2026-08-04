<template>
  <div class="password-page">
    <section class="hero-section">
      <div class="hero-bg" style="background-image:var(--asset-bg-cta-purple)"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <h1>{{ t('changePasswordTitle') }}</h1>
        <p>{{ t('changePasswordDesc') }}</p>
      </div>
    </section>
    <section class="form-section">
      <div class="form-bg" style="background-image:var(--asset-bg-hero-art)"></div>
      <div class="form-overlay"></div>
      <div class="form-inner">
        <div class="glass-card">
          <el-form ref="formRef" :model="form" :rules="rules" label-position="top" size="large" style="max-width: 480px; margin: 0 auto;">
            <el-form-item :label="t('oldPassword')" prop="old_password">
              <el-input v-model="form.old_password" type="password" :placeholder="t('oldPassword')" prefix-icon="Lock" show-password />
            </el-form-item>
            <el-form-item :label="t('newPassword')" prop="new_password">
              <el-input v-model="form.new_password" type="password" :placeholder="t('setPassword')" prefix-icon="Lock" show-password />
            </el-form-item>
            <el-form-item :label="t('confirmNewPassword')" prop="confirm_password">
              <el-input v-model="form.confirm_password" type="password" :placeholder="t('inputConfirmPassword')" prefix-icon="Lock" show-password />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" round size="large" style="width: 100%" :loading="loading" @click="handleChange">{{ t('saveProfile') }}</el-button>
            </el-form-item>
          </el-form>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { changePassword } from '@/api/auth'
import { ElMessage } from 'element-plus'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)

const form = reactive({
  old_password: '',
  new_password: '',
  confirm_password: '',
})

const validateConfirm = (rule, value, callback) => {
  if (value !== form.new_password) {
    callback(new Error(t('passwordMismatch')))
  } else {
    callback()
  }
}

const rules = {
  old_password: [{ required: true, message: t('inputPassword'), trigger: 'blur' }],
  new_password: [
    { required: true, message: t('setPassword'), trigger: 'blur' },
    { min: 6, message: t('passwordMin'), trigger: 'blur' },
  ],
  confirm_password: [
    { required: true, message: t('inputConfirmPassword'), trigger: 'blur' },
    { validator: validateConfirm, trigger: 'blur' },
  ],
}

onMounted(() => {
  if (!userStore.isLoggedIn) {
    router.push('/login?redirect=/change-password')
  }
})

async function handleChange() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await changePassword({ old_password: form.old_password, new_password: form.new_password })
    ElMessage.success(t('passwordChanged'))
    userStore.logout()
    router.push('/login')
  } catch (e) {
    // error handled by interceptor
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.password-page { background: #0d0d1a; }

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

.form-section {
  position: relative; padding: 60px 24px 80px; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
  min-height: 55vh;
}
.form-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.form-overlay { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(13,13,26,0.95) 0%, rgba(20,15,40,0.98) 100%); }
.form-inner { position: relative; z-index: 1; width: 100%; max-width: 600px; }

.glass-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 44px 36px;
  box-shadow: 0 16px 48px rgba(0,0,0,0.3);
}

@media (max-width: 768px) {
  .hero-content h1 { font-size: 30px; }
  .form-section { padding: 32px 16px 60px; }
  .glass-card { padding: 28px 20px; }
}
</style>
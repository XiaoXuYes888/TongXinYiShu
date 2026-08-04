<template>
  <div class="register-page">
    <div class="register-left">
      <div class="register-bg" style="background-image:var(--asset-bg-hero-purple)"></div>
      <div class="register-bg-overlay"></div>
      <div class="register-bg-content">
        <h1>{{ t('siteName') }}</h1>
        <p>{{ t('slogan') }}</p>
      </div>
    </div>
    <div class="register-right">
      <div class="register-card">
        <div class="register-header">
          <span class="logo-icon">🎨</span>
          <h2>{{ t('joinUs') }}</h2>
          <p>{{ t('registerDesc') }}</p>
        </div>
        <el-form ref="formRef" :model="form" :rules="rules" label-position="top" size="large">
          <el-form-item :label="t('username')" prop="username">
            <el-input v-model="form.username" :placeholder="t('setUsername')" prefix-icon="User" />
          </el-form-item>
          <el-form-item :label="t('emailLabel')" prop="email">
            <el-input v-model="form.email" :placeholder="t('inputEmail')" prefix-icon="Message" />
          </el-form-item>
          <el-form-item :label="t('password')" prop="password">
            <el-input v-model="form.password" type="password" :placeholder="t('setPassword')" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-form-item :label="t('confirmPassword')" prop="confirmPassword">
            <el-input v-model="form.confirmPassword" type="password" :placeholder="t('inputConfirmPassword')" prefix-icon="Lock" show-password />
          </el-form-item>
          <div class="child-section">
            <h4 class="child-section-title">{{ t('childInfo') }}</h4>
            <el-row :gutter="16">
              <el-col :span="12">
                <el-form-item :label="t('childName')" prop="child_name">
                  <el-input v-model="form.child_name" :placeholder="t('childNamePlaceholder')" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item :label="t('childAge')" prop="child_age">
                  <el-input-number v-model="form.child_age" :min="3" :max="15" :placeholder="t('agePlaceholder')" style="width: 100%" />
                </el-form-item>
              </el-col>
            </el-row>
          </div>
          <el-form-item :label="t('phone')" prop="phone">
            <el-input v-model="form.phone" :placeholder="t('inputPhone')" prefix-icon="Phone" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" round :loading="loading" style="width: 100%" @click="handleRegister">{{ t('registerBtn') }}</el-button>
          </el-form-item>
        </el-form>
        <div class="register-footer">
          {{ t('hasAccount') }}<router-link to="/login" class="link">{{ t('goToLoginText') }}</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { register as registerApi } from '@/api/auth'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useLangStore } from '@/store/lang'

const router = useRouter()
const langStore = useLangStore()
const { t } = langStore
const formRef = ref()
const loading = ref(false)

const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: '',
  child_name: '',
  child_age: null,
  phone: '',
})

const validateConfirm = (rule, value, callback) => {
  if (value !== form.password) {
    callback(new Error(t('passwordMismatch')))
  } else {
    callback()
  }
}

const rules = {
  username: [
    { required: true, message: t('inputUsername'), trigger: 'blur' },
    { min: 2, max: 20, message: t('usernameLength'), trigger: 'blur' },
  ],
  email: [
    { type: 'email', message: t('invalidEmail'), trigger: 'blur' },
  ],
  password: [
    { required: true, message: t('inputPassword'), trigger: 'blur' },
    { min: 6, message: t('passwordMin'), trigger: 'blur' },
  ],
  confirmPassword: [
    { required: true, message: t('inputConfirmPassword'), trigger: 'blur' },
    { validator: validateConfirm, trigger: 'blur' },
  ],
  phone: [
    { required: true, message: t('inputPhone'), trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: t('invalidPhone'), trigger: 'blur' },
  ],
}

async function handleRegister() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await registerApi(form)
    ElMessage.success(t('registerSuccess'))
    router.push('/login')
  } catch (e) {
    // error handled by interceptor
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-page {
  min-height: calc(100vh - 64px);
  display: flex;
}
.register-left {
  flex: 1; position: relative; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
  min-height: 100%;
}
.register-bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
}
.register-bg-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(102,126,234,0.85) 0%, rgba(118,75,162,0.85) 100%);
}
.register-bg-content {
  position: relative; z-index: 1; text-align: center; color: #fff; padding: 40px;
}
.register-bg-content h1 { font-size: 42px; font-weight: 300; letter-spacing: 3px; margin-bottom: 16px; }
.register-bg-content p { font-size: 18px; opacity: 0.9; }
.register-right {
  flex: 1; display: flex; align-items: center; justify-content: center;
  background: #0d0d1a; padding: 40px; overflow-y: auto;
}
.register-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 40px 36px;
  width: 100%;
  max-width: 480px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}
.register-header { text-align: center; margin-bottom: 28px; }
.logo-icon { font-size: 36px; }
.register-header h2 { font-size: 22px; color: #fff; margin: 10px 0 4px; }
.register-header p { color: rgba(255,255,255,0.6); font-size: 14px; }
.child-section {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 18px;
}
.child-section-title {
  font-size: 15px; color: #ff9a9e; margin-bottom: 16px; font-weight: 600;
}
.register-footer { text-align: center; font-size: 14px; color: rgba(255,255,255,0.6); margin-top: 16px; }
.link { color: #ff9a9e; font-weight: 500; }

@media (max-width: 768px) {
  .register-page { flex-direction: column; }
  .register-left { min-height: 250px; }
  .register-right { padding: 24px; }
}
</style>

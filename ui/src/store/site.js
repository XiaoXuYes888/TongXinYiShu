import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getSiteConfig, getSiteAssets } from '@/api/site'
import { messages } from '@/store/lang'

const defaultConfig = {
  site_name: '童心艺术殿',
  site_name_en: 'Children Art Gallery',
  slogan: '让每个孩子的艺术天赋自由绽放',
  slogan_en: 'Where every child\u2019s art talent blooms',
  logo_url: '',
  favicon_url: '',
  primary_color: '#ff6b6b',
  customer_service_phone: '',
  customer_service_email: '',
  recruitment_email: '',
  address: '',
  address_en: '',
  work_hours: '',
  work_hours_en: '',
  wechat_qr_url: '',
  wechat_id: '',
  weibo_url: '',
  douyin_url: '',
  xiaohongshu_url: '',
  icp_record: '',
  copyright_text: '',
}

// 将 hex 颜色调亮/调暗，用于生成 Element Plus 主色的浅色阶
function shade(hex, percent) {
  const n = parseInt(hex.replace('#', ''), 16)
  if (isNaN(n)) return hex
  let r = (n >> 16) & 255
  let g = (n >> 8) & 255
  let b = n & 255
  r = Math.min(255, Math.max(0, Math.round(r + (255 - r) * percent)))
  g = Math.min(255, Math.max(0, Math.round(g + (255 - g) * percent)))
  b = Math.min(255, Math.max(0, Math.round(b + (255 - b) * percent)))
  return '#' + ((1 << 24) + (r << 16) + (g << 8) + b).toString(16).slice(1)
}

export const useSiteStore = defineStore('site', () => {
  const config = ref({ ...defaultConfig })
  const loaded = ref(false)
  const assets = ref({})

  function applyBrand() {
    const c = config.value

    // 1) 品牌文案回填到 i18n，让所有 t('siteName') / t('slogan') 生效
    if (messages.zh) {
      messages.zh.siteName = c.site_name || messages.zh.siteName
      messages.zh.slogan = c.slogan || messages.zh.slogan
    }
    if (messages.en) {
      messages.en.siteName = c.site_name_en || messages.en.siteName
      messages.en.slogan = c.slogan_en || messages.en.slogan
    }

    // 2) 浏览器标题
    document.title = c.site_name || '童心艺术殿'

    // 3) favicon
    const favUrl = c.favicon_url || c.logo_url
    let link = document.querySelector("link[rel~='icon']")
    if (!link) {
      link = document.createElement('link')
      link.rel = 'icon'
      document.head.appendChild(link)
    }
    if (favUrl) link.href = favUrl

    // 4) 主题色：写入全局 CSS 变量，并覆盖 Element Plus 主色阶
    const base = c.primary_color || '#ff6b6b'
    const root = document.documentElement.style
    root.setProperty('--primary', base)
    root.setProperty('--el-color-primary', base)
    root.setProperty('--el-color-primary-light-3', shade(base, 0.3))
    root.setProperty('--el-color-primary-light-5', shade(base, 0.5))
    root.setProperty('--el-color-primary-light-7', shade(base, 0.7))
    root.setProperty('--el-color-primary-light-8', shade(base, 0.85))
    root.setProperty('--el-color-primary-light-9', shade(base, 0.93))
    root.setProperty('--el-color-primary-dark-2', shade(base, -0.2))
    // 5) 把素材 key 注入为 CSS 变量，便于 CSS 中的静态 url() 引用
    injectAssetsCss()
  }

  async function fetchConfig() {
    if (loaded.value) return config.value
    try {
      const data = await getSiteConfig()
      config.value = { ...defaultConfig, ...(data || {}) }
      loaded.value = true
      applyBrand()
      // 同步拉取背景图等素材，并注入为 CSS 变量
      try {
        const a = await getSiteAssets()
        assets.value = a || {}
        injectAssetsCss()
      } catch (e) { /* 失败则保留内置默认外链兜底 */ }
    } catch (e) {
      console.warn('站点配置拉取失败，使用默认值', e)
    }
    return config.value
  }

  function injectAssetsCss() {
    const root = document.documentElement.style
    Object.entries({ ...assets.value }).forEach(([key, url]) => {
      if (url) root.setProperty('--asset-' + key.replace(/\./g, '-'), `url("${url}")`)
    })
  }
  // 取某素材 key 的地址，缺失则回退到内置默认 unsplash 链
  const ASSET_FALLBACK = {
    'bg.hero.purple': 'https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?w=1920&q=80',
    'bg.hero.art': 'https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=1920&q=80',
    'bg.hero.gallery': 'https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5?w=1920&q=80',
    'bg.hero.workshop': 'https://images.unsplash.com/photo-1423666639041-f56000c27a9a?w=1920&q=80',
    'bg.section.art': 'https://images.unsplash.com/photo-1544717305-2782549b5136?w=1920&q=80',
    'bg.section.canvas': 'https://images.unsplash.com/photo-1482784160689-4d2d7f29e02b?w=1920&q=80',
    'bg.cta.purple': 'https://images.unsplash.com/photo-1523050854058-8df90110c476?w=1920&q=80',
    'bg.hero.kids': 'https://images.unsplash.com/photo-1529156069898-49953e39b3ac?w=1920&q=80',
  }
  function asset(key) {
    return assets.value[key] || ASSET_FALLBACK[key] || ''
  }
  function reset() {
    config.value = { ...defaultConfig }
    loaded.value = false
  }

  return { config, loaded, assets, fetchConfig, reset, applyBrand, asset }
})

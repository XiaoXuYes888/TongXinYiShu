import request from '@/utils/request'

export function getSiteConfig() {
  return request.get('/siteconfig/')
}

export function getSiteAssets() {
  return request.get('/siteconfig/assets/')
}

export function getBanners() {
  return request.get('/siteconfig/banners/')
}

export function getSiteStats() {
  return request.get('/siteconfig/stats/')
}
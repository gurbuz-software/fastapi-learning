// Vite - Modern JavaScript build tool'u
// Vue.js projelerini hızlıca geliştirmek için kullanılır
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// Vite konfigürasyonu
export default defineConfig({
  // Vue.js plugin'ini etkinleştir
  plugins: [vue()],
  
  // Geliştirme sunucusu ayarları
  server: {
    port: 3000,        // Frontend 3000 portunda çalışacak
    host: '0.0.0.0',   // Tüm IP adreslerinden erişime izin ver
    open: true         // Sunucu başladığında tarayıcıyı otomatik aç
  },
  
  // Build ayarları (üretim için)
  build: {
    outDir: 'dist',    // Build dosyalarının çıkacağı klasör
    sourcemap: true    // Debug için source map'leri oluştur
  }
})

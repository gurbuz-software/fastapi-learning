// Vue.js ana giriş dosyası
// Bu dosya Vue.js uygulamasını başlatır ve DOM'a bağlar

// Vue.js'in createApp fonksiyonunu içe aktar
import { createApp } from 'vue'
// Ana uygulama bileşenini içe aktar
import App from './App.vue'

// Vue.js uygulamasını oluştur
const app = createApp(App)

// Global özellikler ekleyebiliriz (opsiyonel)
// Örneğin: app.config.globalProperties.$apiUrl = 'http://localhost:8000'

// Uygulamayı DOM'daki #app elementine bağla ve başlat
app.mount('#app')

// Console'da bilgi mesajı göster (geliştirme amaçlı)
console.log('🚀 Vue.js + FastAPI Öğrenme Projesi başlatıldı!')
console.log('📚 Bu proje Vue.js ve FastAPI öğrenmek için tasarlandı.')
console.log('🔗 Backend API: http://localhost:8000')
console.log('🌐 Frontend: http://localhost:3000')

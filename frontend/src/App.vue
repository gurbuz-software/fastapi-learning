<!-- Vue.js Single File Component (SFC) -->
<!-- Template kısmı - HTML yapısını içerir -->
<template>
  <div class="container">
    <!-- Sayfa başlığı -->
    <h1>Vue.js + FastAPI Öğrenme Projesi</h1>
    <p style="text-align: center; color: #666;">
      🎯 Bu proje Vue.js frontend ve FastAPI backend teknolojilerini öğrenmek için hazırlandı
    </p>

    <!-- API durumu göstergesi -->
    <div style="text-align: center; margin: 20px 0;">
      <span :style="{
        padding: '8px 16px',
        borderRadius: '20px',
        color: 'white',
        backgroundColor: apiDurumu.bagli ? '#27ae60' : '#e74c3c'
      }">
        {{ apiDurumu.bagli ? '✅ API Bağlı' : '❌ API Bağlantısı Yok' }}
      </span>
    </div>

    <!-- Kullanıcı ekleme formu -->
    <div style="background-color: #ecf0f1; padding: 20px; border-radius: 8px; margin: 20px 0;">
      <h2>🆕 Yeni Kullanıcı Ekle</h2>
      
      <div style="display: flex; flex-wrap: wrap; gap: 10px; align-items: end;">
        <!-- Ad input'u -->
        <div>
          <label>Ad:</label><br>
          <input 
            v-model="yeniKullanici.ad" 
            type="text" 
            placeholder="Kullanıcı adı"
            @keyup.enter="kullaniciEkle"
          >
        </div>

        <!-- Email input'u -->
        <div>
          <label>Email:</label><br>
          <input 
            v-model="yeniKullanici.email" 
            type="email" 
            placeholder="email@example.com"
            @keyup.enter="kullaniciEkle"
          >
        </div>

        <!-- Yaş input'u -->
        <div>
          <label>Yaş:</label><br>
          <input 
            v-model.number="yeniKullanici.yas" 
            type="number" 
            placeholder="25"
            min="1"
            max="150"
            @keyup.enter="kullaniciEkle"
          >
        </div>

        <!-- Şifre input'u -->
        <div>
          <label>Şifre:</label><br>
          <input 
            v-model="yeniKullanici.sifre" 
            type="password" 
            placeholder="Güvenli şifre"
            @keyup.enter="kullaniciEkle"
          >
        </div>

        <!-- Ekle butonu -->
        <div>
          <button @click="kullaniciEkle" :disabled="eklemeYukleniyor">
            {{ eklemeYukleniyor ? '⏳ Ekleniyor...' : '➕ Kullanıcı Ekle' }}
          </button>
        </div>
      </div>
    </div>

    <!-- İstatistikler -->
    <div v-if="istatistikler" style="background-color: #3498db; color: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
      <h2>📊 İstatistikler</h2>
      <div style="display: flex; justify-content: space-around; flex-wrap: wrap;">
        <div style="text-align: center;">
          <h3>{{ istatistikler.toplam_kullanici }}</h3>
          <p>Toplam Kullanıcı</p>
        </div>
        <div style="text-align: center;">
          <h3>{{ istatistikler.ortalama_yas }}</h3>
          <p>Ortalama Yaş</p>
        </div>
        <div style="text-align: center;">
          <h3>{{ istatistikler.en_genc }} - {{ istatistikler.en_yasli }}</h3>
          <p>Yaş Aralığı</p>
        </div>
      </div>
    </div>

    <!-- Kullanıcı listesi kontrolleri -->
    <div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
      <h2>👥 Kullanıcı Listesi ({{ kullanicilar.length }} kişi)</h2>
      <div>
        <button @click="kullanicilariGetir" :disabled="yukleniyor">
          {{ yukleniyor ? '⏳ Yükleniyor...' : '🔄 Listeyi Yenile' }}
        </button>
      </div>
    </div>

    <!-- Yükleniyor mesajı -->
    <div v-if="yukleniyor" style="text-align: center; padding: 40px;">
      <p>⏳ Kullanıcılar yükleniyor...</p>
    </div>

    <!-- Kullanıcı listesi tablosu -->
    <div v-else-if="kullanicilar.length > 0" style="overflow-x: auto;">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Ad</th>
            <th>Email</th>
            <th>Yaş</th>
            <th>İşlemler</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="kullanici in kullanicilar" :key="kullanici.id">
            <!-- Normal görüntüle modu -->
            <template v-if="duzenlenenKullanici !== kullanici.id">
              <td>{{ kullanici.id }}</td>
              <td>{{ kullanici.ad }}</td>
              <td>{{ kullanici.email }}</td>
              <td>{{ kullanici.yas }}</td>
              <td>
                <button @click="duzenlemeyeBasla(kullanici)" style="background-color: #f39c12;">
                  ✏️ Düzenle
                </button>
                <button @click="kullaniciSil(kullanici.id)" style="background-color: #e74c3c;" :disabled="silmeYukleniyor[kullanici.id]">
                  {{ silmeYukleniyor[kullanici.id] ? '⏳' : '🗑️' }} Sil
                </button>
              </td>
            </template>

            <!-- Düzenleme modu -->
            <template v-else>
              <td>{{ kullanici.id }}</td>
              <td>
                <input v-model="duzenlemeDatalari.ad" type="text" style="width: 120px;">
              </td>
              <td>
                <input v-model="duzenlemeDatalari.email" type="email" style="width: 150px;">
              </td>
              <td>
                <input v-model.number="duzenlemeDatalari.yas" type="number" style="width: 70px;" min="1" max="150">
              </td>
              <td>
                <button @click="kullaniciGuncelle" style="background-color: #27ae60;" :disabled="guncellemeYukleniyor">
                  {{ guncellemeYukleniyor ? '⏳' : '✅' }} Kaydet
                </button>
                <button @click="duzenlemeIptal" style="background-color: #95a5a6;">
                  ❌ İptal
                </button>
              </td>
            </template>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Kullanıcı yoksa mesajı -->
    <div v-else style="text-align: center; padding: 40px; color: #666;">
      <p>📭 Henüz hiç kullanıcı yok. İlk kullanıcıyı eklemek için yukarıdaki formu kullanın!</p>
    </div>

    <!-- Hata mesajları -->
    <div v-if="hataMesaji" style="background-color: #e74c3c; color: white; padding: 15px; border-radius: 5px; margin: 20px 0;">
      <strong>❌ Hata:</strong> {{ hataMesaji }}
      <button @click="hataMesaji = ''" style="float: right; background-color: transparent; border: 1px solid white;">✕</button>
    </div>

    <!-- Başarı mesajları -->
    <div v-if="basariMesaji" style="background-color: #27ae60; color: white; padding: 15px; border-radius: 5px; margin: 20px 0;">
      <strong>✅ Başarılı:</strong> {{ basariMesaji }}
      <button @click="basariMesaji = ''" style="float: right; background-color: transparent; border: 1px solid white;">✕</button>
    </div>
  </div>
</template>

<script>
// Vue.js Composition API'sini kullanıyoruz
import { ref, onMounted } from 'vue'
// HTTP istekleri için Axios kütüphanesini içe aktar
import axios from 'axios'

export default {
  name: 'App', // Bileşenin adı
  
  // Composition API setup fonksiyonu
  setup() {
    // === REAKTİF VERİLER (Reactive Data) ===
    
    // Kullanıcı listesi - API'den gelecek veriler
    const kullanicilar = ref([])
    
    // Yeni kullanıcı ekleme formu verileri
    const yeniKullanici = ref({
      ad: '',
      email: '',
      yas: '',
      sifre: ''
    })
    
    // Düzenleme verileri
    const duzenlenenKullanici = ref(null) // Hangi kullanıcı düzenleniyor
    const duzenlemeDatalari = ref({})     // Düzenleme form verileri
    
    // Yüklenme durumları
    const yukleniyor = ref(false)           // Genel yükleniyor durumu
    const eklemeYukleniyor = ref(false)     // Kullanıcı ekleme yükleniyor durumu
    const guncellemeYukleniyor = ref(false) // Güncelleme yükleniyor durumu
    const silmeYukleniyor = ref({})         // Her kullanıcı için ayrı silme yükleniyor durumu
    
    // Mesajlar
    const hataMesaji = ref('')
    const basariMesaji = ref('')
    
    // API bağlantı durumu
    const apiDurumu = ref({ bagli: false })
    
    // İstatistikler
    const istatistikler = ref(null)
    
    // API temel URL'i
    const API_BASE_URL = 'http://localhost:8000'
    
    // === YARDIMCI FONKSİYONLAR ===
    
    /**
     * Hata mesajı gösterir ve konsola yazar
     */
    const hataGoster = (mesaj, hataDetayi = null) => {
      hataMesaji.value = mesaj
      if (hataDetayi) {
        console.error('API Hatası:', hataDetayi)
      }
      // 5 saniye sonra hata mesajını otomatik temizle
      setTimeout(() => {
        hataMesaji.value = ''
      }, 5000)
    }
    
    /**
     * Başarı mesajı gösterir
     */
    const basariGoster = (mesaj) => {
      basariMesaji.value = mesaj
      // 3 saniye sonra başarı mesajını otomatik temizle
      setTimeout(() => {
        basariMesaji.value = ''
      }, 3000)
    }
    
    /**
     * Form verilerini temizler
     */
    const formuTemizle = () => {
      yeniKullanici.value = {
        ad: '',
        email: '',
        yas: '',
        sifre: ''
      }
    }
    
    // === API FONKSİYONLARI ===
    
    /**
     * API bağlantısını test eder
     */
    const apiDurumuKontrolEt = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/`)
        apiDurumu.value.bagli = true
        console.log('✅ API bağlantısı başarılı:', response.data)
      } catch (error) {
        apiDurumu.value.bagli = false
        console.warn('⚠️ API bağlantısı kurulamadı:', error.message)
      }
    }
    
    /**
     * Tüm kullanıcıları getirir
     */
    const kullanicilariGetir = async () => {
      yukleniyor.value = true
      try {
        // FastAPI'den kullanıcı listesini çek
        const response = await axios.get(`${API_BASE_URL}/kullanicilar`)
        kullanicilar.value = response.data
        console.log('📋 Kullanıcılar getirildi:', kullanicilar.value.length, 'kullanıcı')
      } catch (error) {
        hataGoster('Kullanıcılar yüklenirken hata oluştu', error)
        kullanicilar.value = [] // Hata durumunda listeyi temizle
      } finally {
        yukleniyor.value = false
      }
    }
    
    /**
     * İstatistikleri getirir
     */
    const istatistikleriGetir = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/istatistikler`)
        istatistikler.value = response.data
        console.log('📊 İstatistikler güncellendi:', istatistikler.value)
      } catch (error) {
        console.warn('İstatistikler yüklenirken hata:', error)
        istatistikler.value = null
      }
    }
    
    /**
     * Yeni kullanıcı ekler
     */
    const kullaniciEkle = async () => {
      // Form doğrulaması
      if (!yeniKullanici.value.ad.trim()) {
        hataGoster('Ad alanı boş olamaz')
        return
      }
      
      if (!yeniKullanici.value.email.trim()) {
        hataGoster('Email alanı boş olamaz')
        return
      }
      
      if (!yeniKullanici.value.yas || yeniKullanici.value.yas < 1) {
        hataGoster('Geçerli bir yaş giriniz')
        return
      }
      
      if (!yeniKullanici.value.sifre.trim()) {
        hataGoster('Şifre alanı boş olamaz')
        return
      }
      
      eklemeYukleniyor.value = true
      
      try {
        // FastAPI'ye POST isteği gönder
        const response = await axios.post(`${API_BASE_URL}/kullanicilar`, yeniKullanici.value)
        console.log('✅ Yeni kullanıcı eklendi:', response.data)
        
        basariGoster(`${response.data.ad} kullanıcısı başarıyla eklendi!`)
        formuTemizle() // Formu temizle
        
        // Listeyi ve istatistikleri yeniden yükle
        await kullanicilariGetir()
        await istatistikleriGetir()
        
      } catch (error) {
        if (error.response && error.response.data && error.response.data.detail) {
          hataGoster(error.response.data.detail)
        } else {
          hataGoster('Kullanıcı eklenirken hata oluştu', error)
        }
      } finally {
        eklemeYukleniyor.value = false
      }
    }
    
    /**
     * Kullanıcı düzenlemeye başlar
     */
    const duzenlemeyeBasla = (kullanici) => {
      duzenlenenKullanici.value = kullanici.id
      duzenlemeDatalari.value = {
        ad: kullanici.ad,
        email: kullanici.email,
        yas: kullanici.yas
      }
      console.log('✏️ Düzenleme başladı:', kullanici.ad)
    }
    
    /**
     * Düzenlemeyi iptal eder
     */
    const duzenlemeIptal = () => {
      duzenlenenKullanici.value = null
      duzenlemeDatalari.value = {}
      console.log('❌ Düzenleme iptal edildi')
    }
    
    /**
     * Kullanıcı bilgilerini günceller
     */
    const kullaniciGuncelle = async () => {
      guncellemeYukleniyor.value = true
      
      try {
        // Sadece değişen alanları gönder
        const guncellemeDatalari = {}
        
        if (duzenlemeDatalari.value.ad && duzenlemeDatalari.value.ad.trim()) {
          guncellemeDatalari.ad = duzenlemeDatalari.value.ad.trim()
        }
        
        if (duzenlemeDatalari.value.email && duzenlemeDatalari.value.email.trim()) {
          guncellemeDatalari.email = duzenlemeDatalari.value.email.trim()
        }
        
        if (duzenlemeDatalari.value.yas && duzenlemeDatalari.value.yas > 0) {
          guncellemeDatalari.yas = duzenlemeDatalari.value.yas
        }
        
        // FastAPI'ye PUT isteği gönder
        const response = await axios.put(
          `${API_BASE_URL}/kullanicilar/${duzenlenenKullanici.value}`, 
          guncellemeDatalari
        )
        
        console.log('✅ Kullanıcı güncellendi:', response.data)
        basariGoster(`${response.data.ad} kullanıcısı başarıyla güncellendi!`)
        
        // Düzenleme modunu kapat
        duzenlemeIptal()
        
        // Listeyi ve istatistikleri yeniden yükle
        await kullanicilariGetir()
        await istatistikleriGetir()
        
      } catch (error) {
        if (error.response && error.response.data && error.response.data.detail) {
          hataGoster(error.response.data.detail)
        } else {
          hataGoster('Kullanıcı güncellenirken hata oluştu', error)
        }
      } finally {
        guncellemeYukleniyor.value = false
      }
    }
    
    /**
     * Kullanıcıyı siler
     */
    const kullaniciSil = async (kullaniciId) => {
      // Onay iste
      if (!confirm('Bu kullanıcıyı silmek istediğinizden emin misiniz?')) {
        return
      }
      
      // Bu kullanıcı için silme durumunu aktif et
      silmeYukleniyor.value[kullaniciId] = true
      
      try {
        // FastAPI'ye DELETE isteği gönder
        const response = await axios.delete(`${API_BASE_URL}/kullanicilar/${kullaniciId}`)
        console.log('🗑️ Kullanıcı silindi:', response.data)
        
        basariGoster('Kullanıcı başarıyla silindi!')
        
        // Listeyi ve istatistikleri yeniden yükle
        await kullanicilariGetir()
        await istatistikleriGetir()
        
      } catch (error) {
        if (error.response && error.response.data && error.response.data.detail) {
          hataGoster(error.response.data.detail)
        } else {
          hataGoster('Kullanıcı silinirken hata oluştu', error)
        }
      } finally {
        // Silme durumunu pasif et
        delete silmeYukleniyor.value[kullaniciId]
      }
    }
    
    // === LIFECYCLE HOOKS ===
    
    /**
     * Bileşen mount edildikten sonra çalışır
     */
    onMounted(async () => {
      console.log('🎯 Vue.js bileşeni yüklendi, API bağlantısı kontrol ediliyor...')
      
      // API durumunu kontrol et
      await apiDurumuKontrolEt()
      
      // Eğer API bağlıysa verileri yükle
      if (apiDurumu.value.bagli) {
        await kullanicilariGetir()
        await istatistikleriGetir()
      }
    })
    
    // === TEMPLATE'TE KULLANILACAK FONKSİYON VE VERİLERİ DÖNDÜR ===
    return {
      // Veriler
      kullanicilar,
      yeniKullanici,
      duzenlenenKullanici,
      duzenlemeDatalari,
      yukleniyor,
      eklemeYukleniyor,
      guncellemeYukleniyor,
      silmeYukleniyor,
      hataMesaji,
      basariMesaji,
      apiDurumu,
      istatistikler,
      
      // Fonksiyonlar
      kullanicilariGetir,
      kullaniciEkle,
      duzenlemeyeBasla,
      duzenlemeIptal,
      kullaniciGuncelle,
      kullaniciSil
    }
  }
}
</script>

<!-- Scoped CSS stilleri -->
<style scoped>
/* Bileşene özel stiller */
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

/* Responsive tasarım için medya sorguları */
@media (max-width: 768px) {
  .container {
    padding: 10px;
  }
  
  table {
    font-size: 14px;
  }
  
  input {
    width: 100%;
    margin: 2px 0;
  }
  
  button {
    margin: 2px;
    padding: 8px 12px;
  }
}

/* Animasyon efektleri */
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.5s;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* Hover efektleri */
button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

input:focus {
  outline: none;
  border-color: #3498db;
  box-shadow: 0 0 5px rgba(52, 152, 219, 0.3);
}
</style>

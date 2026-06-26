# 🏥 Veri Tabanı Entegreli Hasta Takip ve Randevu Otomasyon Sistemi

Bu proje; [cite_start]Python programlama dili kullanılarak, nesneye yönelik programlama ve modüler tasarım prensiplerine uygun olarak geliştirilmiş dosya tabanlı (File I/O) bir **Hastane Yönetim Sistemi** simülasyonudur[cite: 30, 31]. [cite_start]Proje, harici bir SQL veri tabanına ihtiyaç duymadan, tüm dinamik kayıt süreçlerini ilişkisel metin dosyaları (`.txt`) üzerinden gerçek zamanlı olarak yürütür ve verilerin kalıcılığını (persistence) sağlar[cite: 31, 32].

---

## Dosya Mimarisi ve Veri Tabanı Yapısı

[cite_start]Sistem, verileri birbiriyle ilişkili metin dosyalarında tablo yapısına benzer bir hiyerarşiyle saklar[cite: 31]:

1. [cite_start]**`23100011076.py`**: Sistemin tüm iş mantığını (Business Logic), kullanıcı arayüzü (CLI) döngülerini ve dosya okuma/yazma algoritmalarını içeren ana kaynak kod dosyası[cite: 31, 46].
2. **`23100011076_hasta_bilgileri.txt`**: Sistemdeki hastaların T.C. [cite_start]Kimlik Numarası, Ad-Soyad, Telefon, Doğum Tarihi, Cinsiyet, Yaşadığı Şehir ve dinamik olarak hesaplanan Yaş parametrelerini tutar[cite: 31, 32].
3. [cite_start]**`23100011076_ilaclar.txt`**: İlaçların barkod numaralarını, stok miktarlarını ve fiyatlarını saklamasının yanı sıra; nöbetçi eczane listelerini, doktor mesai saatlerini ve hastalara uygulanan tıbbi test kayıtlarını (Örn: Kan Grubu, Hamilelik Testi vb.) barındırır[cite: 31, 33, 34].
4. [cite_start]**`23100011076_nakil_hasta_bilgileri.txt`**: Hastaneden başka bir kuruma sevk/nakil işlemi gerçekleştirilen hastaların T.C. numaralarını, nakil tarihlerini ve nakledildikleri kurum bilgilerini arşivler[cite: 31, 35].
5. [cite_start]**`23100011076_randevu.txt`**: Hastaların seçtiği doktor ve poliklinik bilgilerini, çakışmaları önlemek adına rezerve edilen randevu saatleriyle birlikte kaydeder[cite: 31, 35].

---

## 🚀 Fonksiyonel Özellikler ve Modüller

### 1. Hasta Yönetim Modülü (CRUD)
* **Hasta Kayıt (`hasta_kayit`):** Kullanıcıdan alınan 11 haneli T.C. kimlik numarası kontrolüyle yeni hasta kaydeder[cite: 36]. [cite_start]Fonksiyon içinde çalışan iç fonksiyon (nested function) sayesinde doğum tarihinden gün/ay/yıl bazında net yaş hesaplaması yapar[cite: 36].
* [cite_start]**Hasta Listeleme & Arama (`hasta_listele`, `hasta_arama`):** Dosyada kayıtlı tüm hastaları düzenli bir tablo formatında ekrana basar veya T.C. kimlik numarası üzerinden nokta atışı sorgulama yapar[cite: 37].
* **Hasta Güncelleme & Silme (`hasta_guncelle`, `hasta_sil`):** T.C. ile eşleşen hastanın ad, soyad, telefon veya kimlik bilgilerini dinamik olarak günceller ya da kaydını sistemden tamamen kaldırır[cite: 37, 38].

### 2. Randevu ve Mesai Senkronizasyonu
* [cite_start]**Dinamik Randevu Alımı (`randevu_al`):** Hasta bilgilerini aldıktan sonra, sistem içerisindeki `doktormesai` fonksiyonunu tetikler[cite: 46]. [cite_start]Doktorun ilgili gün ve saatteki çalışma durumu kontrol edilerek çakışmasız, optimize bir randevu takvimi oluşturulur ve `randevu.txt` dosyasına yazılır[cite: 46].

### 3. Nakil ve Sevk Protokolü
* [cite_start]**Hasta Nakil İşlemleri (`hasta_nakil`):** Başka bir kuruma sevk edilmek istenen hastanın nakil talebini oluşturur[cite: 39]. [cite_start]Bilgileri `nakil_hasta_bilgileri.txt` arşivine aktarırken, hastane aktif listesinden (`hasta_bilgileri.txt`) verisini güvenli bir şekilde silerek veri tutarlılığını korur[cite: 39].
* [cite_start]**Nakil Listeleme (`nakil_hastalar_listele`):** Sistem üzerinden nakil işlemi gerçekleştirilmiş tüm hastaların güncel listesini ekrana aktarır[cite: 40].

### 4. Medikal Sağlık Hesaplayıcıları (`hesapla`)
[cite_start]Sistem, klinik kararlara yardımcı olmak adına bünyesinde 4 adet gelişmiş matematiksel analiz fonksiyonu barındırır[cite: 43]:
* [cite_start]**Vücut Kitle Endeksi (VKE):** Boy ve kilo parametrelerine göre endeksi hesaplar, hastanın ideal kilo durumunu kategorize eder[cite: 43].
* **Tansiyon Uygunluk Kontrolü:** Girilen büyük ve küçük tansiyon değerlerini tıbbi referans aralıklarıyla kıyaslayarak risk analizi yapar[cite: 43].
* [cite_start]**Yaş Analizörü:** Detaylı zaman algoritmasıyla hastanın kaç yıl, kaç ay ve kaç gündür yaşadığını hesaplar[cite: 43].
* [cite_start]**Bazal Metabolizma Hızı (BMH):** Cinsiyet, yaş, boy ve kilo verilerini kullanarak formül doğrultusunda günlük kalori ihtiyacını hesaplar[cite: 43].

### 5. Laboratuvar ve Eczane Modülleri
* **Test Sonuç Girişi (`test_giris`):** Hamilelik, Kan Grubu ve Covid-19 test sonuçlarını ilgili hastanın T.C. kimlik numarasıyla eşleştirerek `ilaclar.txt` dosyası altında loglar[cite: 34, 44].
* **Tüm Testleri Görüntüleme (`test_hayıtlarınınhepsi`):** Dosyaya kaydedilmiş laboratuvar test sonuçlarını geriye dönük olarak ekrana listeler[cite: 45].
* **İlaç Barkod Arama (`ilac_arama`):** Girilen barkod numarasına göre ilacın stok durumunu, ücretini ve tam adını ekrana listeler[cite: 41].
* **Nöbetçi Eczane Takibi (`nobetcı_ecz`):** Sistemde tanımlı 3 haftalık nöbetçi eczane takvimini tarih aralıklarına göre ekrana basar[cite: 42].

---

##  Kurulum ve Çalıştırma Talimatı

Uygulamanın sorunsuz çalışması için tüm `.txt` veri dosyalarının ve ana `.py` kod dosyasının bilgisayarınızda **aynı klasör (dizin) içerisinde** bulunması gerekmektedir.

1. Bu depoyu (repository) bilgisayarınıza indirin veya klonlayın.
2. Terminal, Komut İstemi (CMD) veya PowerShell uygulamasını açın.
3. Proje dosyalarının yer aldığı dizine geçiş yapın:
   ```bash
   cd Hastane-Otomasyon-Sistemi

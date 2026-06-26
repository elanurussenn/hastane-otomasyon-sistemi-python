# 🏥 Hasta Takip ve Randevu Otomasyon Sistemi

Bu proje, Python programlama dili kullanılarak geliştirilmiş, dosya tabanlı (File I/O) bir **Hastane Otomasyon Sistemi** simülasyonudur. Sistem; hasta kayıtları, ilaç takipleri, randevular ve nakil işlemleri gibi temel hastane yönetim süreçlerini dinamik olarak yönetir.

## Proje Yapısı ve Dosyalar

* **`23100011076.py`**: Programın ana algoritmasını, kullanıcı arayüzü döngülerini ve dosya işleme fonksiyonlarını içeren ana kaynak kod dosyası.
* **`23100011076_hasta_bilgileri.txt`**: Hastaların temel kimlik ve tanı bilgilerini saklayan veri dosyası.
* **`23100011076_ilaclar.txt`**: Sistemde tanımlı ilaç listelerini ve hasta-ilaç eşleşmelerini tutan veri dosyası.
* **`23100011076_nakil_hasta_bilgileri.txt`**: Başka kurumlara sevk edilen veya nakil gelen hastaların geçmiş kayıtlarını barındıran veri dosyası.
* **`23100011076_randevu.txt`**: Doktor-hasta randevu saatlerini ve poliklinik planlamalarını saklayan veri dosyası.

##  Öne Çıkan Özellikler

* **Kalıcı Veri Yönetimi (Persistent Storage):** SQL veri tabanı yerine Python File I/O (Dosya Giriş/Çıkış) işlemleri kullanılarak veriler metin dosyalarında güvenle saklanır, program kapansa bile kaybolmaz.
* **İlişkili Veri Yapısı:** Hasta ID'leri üzerinden randevular, ilaçlar ve nakil bilgileri birbiriyle ilişkili şekilde çalışır.
* **Modüler Yönetim:** Poliklinik süreçleri, ilaç takipleri ve randevu çakışma kontrolleri dinamik olarak yönetilir.

##  Nasıl Çalıştırılır?

Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz:

1. Bu depoyu (repository) bilgisayarınıza indirin.
2. Tüm dosyaların (`.py` ve `.txt` dosyaları) **aynı klasör içinde** olduğundan emin olun.
3. Terminal veya komut satırını açarak ilgili klasöre gidin ve şu komutu çalıştırın:
   ```bash
   python 23100011076.py

# Özel PCA ve SVD ile Genomik Verilerden Soy Tahmini

İnsan genetik verilerini (Tek Nükleotid Polimorfizmleri - SNP'ler) kullanarak coğrafi köken tahmini yapan uçtan uca bir veri bilimi boru hattı (pipeline). Algoritmik şeffaflığı korumak ve temel yazılım mühendisliği prensiplerini göstermek amacıyla, bu projede boyut indirgeme işlemleri için kara kutu (black-box) kütüphaneler (`sklearn` vb.) kullanılmamıştır. Bunun yerine, tamamen sıfırdan yazılmış bir SVD (Tekil Değer Ayrışımı) algoritmasıyla güçlendirilmiş **özel bir Temel Bileşenler Analizi (PCA) mimarisi** geliştirilmiştir.

## 🚀 Öne Çıkan Mühendislik Yaklaşımları

* **Özel Lineer Cebir Motoru:** Özdeğerleri (eigenvalues) ve özvektörleri `sklearn` kullanmadan manuel olarak çıkarmak için **Power Iteration ve Deflation** yöntemlerini kullanan SVD algoritması sıfırdan koda dökülmüştür.
* **Bellek Optimizasyonu (Truncated SVD):** 5000 boyutlu devasa bir matris üzerinde tam bir SVD hesaplamak işlemci ve bellek açısından son derece verimsizdir. Algoritma, yalnızca en önemli ilk 50 temel bileşeni hesaplayacak şekilde optimize edilmiş, bellek ayak izi (memory footprint) ve işlem süresi dramatik şekilde düşürülmüştür.
* **Boyutluluk Lanetini (Curse of Dimensionality) Aşma:** Temel biyolojik varyansı korurken, özellik uzayı %99.6 oranında sıkıştırılmış (5.000 SNP'den en etkili 20 genetik marköre inilmiş) ve KNN algoritmasının hızla/hatasız çalışması sağlanmıştır.
* **Modüler Veri Boru Hattı:** Dosya okuma/yazma (I/O) işlemleri, veri ön işleme (eksik verilerin sızıntısız ortalama ile doldurulması), matematiksel mantık ve model eğitimi adımları birbirine karışmayacak şekilde modüler bir mimariyle ayrılmıştır.

## 🧠 Metodoloji

1. **Veri Ön İşleme:** SNP'ler ve bireyler için eksiklik oranlarına (missingness thresholds) dayalı kalite kontrol filtrelemesi ve eğitim seti bazlı ortalama atama (mean imputation).
2. **Boyut İndirgeme:** Yüksek boyutlu veriyi düşük boyutlu bir uzaya yansıtmak için özel PCA motoruyla temel eksenlerin çıkarılması.
3. **Özellik Seçimi (Feature Selection):** Özvektör ağırlıklarına dayalı olarak en yüksek PCA korelasyonuna sahip 20 SNP'nin puanlanıp seçilmesi.
4. **Sınıflandırma:** K-En Yakın Komşu (KNN, k=5) sınıflandırıcısı ile coğrafi popülasyon yapılarının (TSI, YRI, CHB, JPT) tahmin edilmesi.

## 📊 Sonuçlar

Model, boyutluluk 5000'den sadece 20 SNP'ye düşürülmesine rağmen **%73.44** test doğruluğu elde etmiştir. Geografik olarak izole edilmiş popülasyonlar (Avrupa/TSI ve Afrika/YRI) için kusursuz bir kümeleme başarısı gösterirken; genetik olarak birbirine çok yakın olan Doğu Asya popülasyonlarının (CHB ve JPT) matematiksel ve biyolojik yakınlığını 2 boyutlu uzayda başarıyla haritalandırmıştır.

## 💻 Kullanılan Teknolojiler
* **Dil:** Python 3.x
* **Kütüphaneler:** NumPy (Matris işlemleri), Pandas (Veri manipülasyonu), Matplotlib (Görselleştirme)
* **Konseptler:** Lineer Cebir, Boyut İndirgeme, Makine Öğrenmesi, Yazılım Mimarisi (Data Pipeline)

## ⚙️ Nasıl Çalıştırılır
1. Repoyu bilgisayarınıza klonlayın:
```bash
git clone [https://github.com/yigitdonmez/genomic-ancestry-pca.git](https://github.com/yigitdonmez/genomic-ancestry-pca.git)
```
2. Gerekli kütüphaneleri kurun:
```bash
pip install -r requirements.txt
```
3. Boru hattını çalıştırmak ve grafikleri (Scree, Scatter, Cumulative Variance) yeniden üretmek için `main.ipynb` dosyasını çalıştırın. *(Not: 5000-SNP'lik ham veri seti, boyut limitleri nedeniyle bu repoya dahil edilmemiştir).*

## ⚠️ Akademik Dürüstlük

Bu depo, bir üniversite dönem projesi için hazırladığım kişisel çalışmamı içermektedir. Kaynak kodlar; **sadece** akademik dönem ve notlandırma süreci resmi olarak sona erdikten sonra portföy gösterimi, açık kaynak paylaşımı ve eğitim amaçlarıyla herkese açık hale getirilmiştir.

Eğer bu veya benzeri bir dersi alan bir lisans öğrencisiyseniz, lütfen kurumunuzun akademik dürüstlük ve intihal (kopya) karşıtı politikalarına saygı gösterin. Bu deponun, ödevleriniz için doğrudan bir kaynak veya kopya materyali olarak kullanılması kesinlikle tavsiye edilmez. Bu kodu kopyalayan veya kötüye kullanan kişilerin karşılaşabileceği hiçbir akademik ceza, disiplin işlemi veya not düşürme durumundan şahsım adına sorumluluk kabul etmiyorum.

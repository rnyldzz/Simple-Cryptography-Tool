# Basit Kriptografi Aracı (Simple Cryptography Tool)

Bu proje, temel Sezar şifreleme algoritmasını kullanarak metinleri şifreleyen ve çözen basit, komut satırı tabanlı bir Python uygulamasıdır. Amacı, kriptografinin temel prensiplerini uygulamalı bir şekilde öğrenmektir.

## Özellikler

- Kullanıcıdan alınan metni ve sayısal anahtarı kullanarak Sezar şifrelemesi yapar.
- Şifrelenmiş metni aynı anahtarı kullanarak çözer ve orijinal haline döndürür.
- Boşluklar, rakamlar ve noktalama işaretleri gibi harf olmayan karakterleri işlem dışı bırakır.
- Büyük ve küçük harf duyarlıdır (örneğin, 'A' ve 'a' farklı şekilde işlenir).

## Teknik Detaylar

### Çalışma Mantığı

Bu araç, Sezar şifrelemesinin temel mantığına dayanır. Her karakter, alfabede belirli bir sayı (anahtar) kadar kaydırılır.

- **Şifreleme:** Her harfin ASCII değeri (`ord()` fonksiyonu ile) alınır. Bu değer, anahtar kadar artırılır ve alfabenin 26 harften oluşması sebebiyle 26'ya göre modu alınır. Son olarak, yeni ASCII değeri tekrar karaktere dönüştürülür (`chr()` fonksiyonu ile).
  - Örnek: `(ord('A') - 65 + 3) % 26 + 65` komutu, 'A' harfini 3 birim kaydırarak 'D' harfine dönüştürür.
- **Çözme:** Şifreleme işleminin tam tersi yapılır. Anahtar değeri çıkarılarak veya anahtarın negatif değeri kullanılarak metin orijinal haline döndürülür.

### Geliştirme Ortamı

Bu projeyi çalıştırmak için bilgisayarınızda bir Python yorumlayıcısının yüklü olması yeterlidir. Proje, Python 3.x versiyonlarında test edilmiştir.

## Nasıl Kurulur ve Çalıştırılır?

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin.

1.  **Depoyu Klonlayın:**
    Terminalinizi açın ve aşağıdaki komutu kullanarak depoyu yerel bilgisayarınıza klonlayın:
    ```bash
    git clone [https://github.com/KULLANICI_ADINIZ/proje_adi.git](https://github.com/KULLANICI_ADINIZ/proje_adi.git)
    ```
    *(Not: `KULLANICI_ADINIZ` ve `proje_adi` kısımlarını kendi GitHub kullanıcı adınız ve deponuzun adıyla değiştirin.)*
2.  **Klasöre Gidin:**
    Klonlama işleminden sonra, projenin bulunduğu klasöre gidin:
    ```bash
    cd proje_adi
    ```

3.  **Uygulamayı Çalıştırın:**
    Aşağıdaki komutu kullanarak uygulamayı başlatın:
    ```bash
    python3 sezar.py
    ```

4.  **Kullanım:**
    Uygulama sizden önce şifrelenecek metni, ardından da sayısal bir anahtar girmesini isteyecektir. Metni girip Enter'a bastıktan sonra anahtarı girin ve tekrar Enter'a basın. Uygulama, şifrelenmiş ve çözülmüş metinleri ekrana yazdıracaktır.




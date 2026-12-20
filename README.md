# İşaretle – Yapay Zekâ Destekli İşaret Dili Öğrenme Uygulaması

Girişimcilik dersi projesi. Kullanıcının kamerada yaptığı el işaretini tanıyıp
anında doğru/yanlış geri bildirimi veren, ASL alfabesi öğrenme prototipi.

## Problem
İşitme engelli bireylerle iletişim kurması gereken aileler, öğretmenler ve hizmet
çalışanları çoğunlukla işaret dili bilmiyor. Kamera ile harf geri bildirimi veren
uygulamalar mevcut olsa da bunların çoğu ASL odaklıdır; yapılan araştırmada Türk
İşaret Dili için böyle bir araç bulunamamıştır. Rakip analizi için
[docs/pazar_ve_rakip_analizi.md](docs/pazar_ve_rakip_analizi.md) dosyasına bakın.

## Çözüm
Kamera ile işaret pratiği, anında geri bildirim ve puanlama.

## Veri setleri
| Kullanım | Veri seti | Lisans |
|---|---|---|
| Eğitim | [Images of ASL Alphabet Gestures](https://data.mendeley.com/datasets/48dg9vhmyk/2) (Mendeley Data, 2024) | CC BY 4.0 |
| Bağımsız test | [American Sign Language Alphabet Dataset](https://data.mendeley.com/datasets/jdyksv2jhh/1) (Mendeley Data, 2025) | CC BY 4.0 |

Veriler repoya dahil değildir. Eğitim setinde zip içindeki `Type_01_(Raw_Gesture)`
(ham el fotoğrafları) klasörü kullanıldı; her harften 1500 görüntü çıkarıldı.
Bağımsız test için ikinci setten her harften rastgele 300 görüntü alındı.
J ve Z harfleri hareketli olduğu için kapsam dışıdır (24 sınıf).

## Yöntem
1. MediaPipe Hands ile 21 el noktası çıkarılır ve bilek noktasına göre normalize edilir (63 özellik).
2. Görüntüler kareye tamamlanıp etrafına boşluk eklenir. Bu adım ve tespit eşiğinin 0,5'ten 0,2'ye düşürülmesi birlikte, ilk veri setinde el tespit oranını %39,7'den %60,6'ya çıkardı; ikisinin katkısı ayrı ölçülmedi.
3. Harf başına en fazla 800 örnek alınarak sınıflar dengelenir (18.663 örnek).
4. Random Forest ve MLP karşılaştırılır (%80 eğitim / %20 test).
5. Eğitimde kullanılmayan ikinci veri setiyle bağımsız test yapılır.
6. Streamlit ile kamera/fotoğraf destekli demo.

## Kurulum (Python 3.11, MediaPipe 0.10.21)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt

## Veri hazırlama
İki veri seti de Mendeley'den iç içe zip olarak iniyor. Zip'ler `data\` altına
aşağıdaki yollara açılmalıdır (ilk zip'ten çıkan `Root.zip` ve
`ASL Alphabet Dataset Cabana 2025.zip` dosyalarına dokunmadan):

- Eğitim: `data\asl\Images of American Sign Language (ASL) Alphabet Gestures\Root.zip`
- Bağımsız test: `data\asl2\American Sign Language Alphabet Dataset\ASL Alphabet Dataset Cabana 2025.zip`

Windows'un `tar` komutu `Root.zip`'i "Damaged Zip archive" hatasıyla açamadığı için
betikler zip'i doğrudan .NET ile okuyup yalnızca gereken görüntüleri çıkarır:

    powershell -ExecutionPolicy Bypass -File scripts\prepare_train_data.ps1 -Zip "data\asl\Images of American Sign Language (ASL) Alphabet Gestures\Root.zip"
    powershell -ExecutionPolicy Bypass -File scripts\prepare_external_data.ps1 -Zip "data\asl2\American Sign Language Alphabet Dataset\ASL Alphabet Dataset Cabana 2025.zip"

Eğitim betiği zip'teki `Type_01_(Raw_Gesture)` klasöründen (ham el fotoğrafları)
her harften en fazla 1500 görüntüyü `data\asl_raw_big` altına çıkarır. Test betiği
`__MACOSX` çöp klasörünü atlayıp her harften en fazla 300 görüntüyü
`data\asl2_raw` altına çıkarır.

## Çalıştırma
    python extract_features.py --data_dir data\asl_raw_big --out features.csv --per_class 1500
    python train.py --csv features.csv
    python extract_features.py --data_dir data\asl2_raw --out features_external.csv --per_class 300
    python evaluate_external.py --csv features_external.csv
    streamlit run app.py
    python -m pytest
## Sonuçlar
Aynı veri seti içinde rastgele bölme (3.733 test örneği, 24 sınıf):

| Model | Doğruluk | Makro F1 |
|---|---|---|
| Random Forest | 0,9778 | 0,9774 |
| MLP | 0,9775 | 0,9775 |

İki model arasındaki fark ihmal edilebilir düzeydedir. Kaydedilen model makro F1'e göre MLP'dir.

Bağımsız veri seti (modelin hiç görmediği ikinci veri seti): **%84,0** doğruluk (6.964 örnek).

Kendi elimle canlı kamera denemesi: 20 harften 16'sı doğru tanındı. Yanlış tanınanlar arasında G harfi vardır.

El tespit oranı (MediaPipe'ın elin noktalarını bulabildiği görüntüler):
- Eğitim seti: %60,6 (21.816 / 36.000)
- Bağımsız test seti: %96,7 (6.964 / 7.200)

![Karışıklık matrisi](results/confusion_matrix.png)
![Bağımsız test karışıklık matrisi](results/external_confusion_matrix.png)

## İş modeli ve pazar
- [İş Modeli Kanvası](docs/is_modeli_kanvasi.md)
- [Pazar ve rakip analizi](docs/pazar_ve_rakip_analizi.md)
- [Ön proje raporu](docs/on_proje_raporu.pdf)

Gelir modeli: bireyler için freemium abonelik; hastane, belediye, okul gibi kurumlar için lisans.

## Sınırlılıklar
- Eğitim verisi 3 kişiden toplandı. Rastgele bölmede aynı kişilerin görüntüleri hem eğitime hem teste düşebildiği için %97,8 iyimser bir rakamdır. Bağımsız test (%84,0) ve canlı deneme (16/20) yeni kullanıcılarda daha düşük doğruluk beklenmesi gerektiğini gösteriyor.
- Eğitim setindeki görüntülerin yaklaşık %39'unda MediaPipe eli bulamadı (%60,6 tespit). Bulunamayan görüntüler eğitime girmedi.
- Canlı deneme yalnızca 20 harfle ve tek kişiyle yapıldı, kesin bir doğruluk tahmini için yetersizdir.
- ASL kullanıldı, Türk İşaret Dili'ne doğrudan uygun değildir.
- Yalnızca sabit harfler desteklenir.

## Gelecek çalışma
Türk İşaret Dili verisiyle yeniden eğitim, kullanıcıdan örnek toplayarak kişiye uyarlama, kelime düzeyi tanıma, mobil uygulama.

## Not
Kod geliştirme sürecinde yapay zekâ asistanı (Claude) desteği alınmıştır.




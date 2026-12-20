# Pazar ve Rakip Analizi

## Pazar büyüklüğü
- **Dünya:** Dünya Sağlık Örgütü'ne göre 1,5 milyar kişi bir ölçüde işitme kaybıyla yaşıyor, yaklaşık 430 milyonu rehabilitasyon gerektiriyor. ([DSÖ bilgi notu](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss), [DSÖ](https://www.who.int/features/factfiles/deafness/en/))
- **Türkiye:** TÜİK Türkiye Sağlık Araştırması 2022'ye göre işitme sorunu olanların oranı tüm yaşlarda %3,8. ([TBMM soru önergesi](https://cdn.tbmm.gov.tr/KKBSPublicFile/D28/Y3/T7/WebOnergeMetni/902980d1-9cc9-4df2-801b-08f9d2d41c29.pdf))
- **Türkiye (farklı ölçüm):** İşitmede zorluk yaşayanlar %1,1, yaklaşık 836.000 kişi. ([EYHGM İstatistik Bülteni, Mayıs 2023](https://www.aile.gov.tr/media/140501/eyhgm_istatistik_bulteni_mayis_23.pdf))
- **Hedef segment:** Bu sayılar işitme kaybı olan kişileri gösterir; İşaretle'nin müşterisi ise onlarla iletişim kuran aileler, öğretmenler ve hizmet personelidir. DSÖ, bu grupların işaret dilini öğrenmesini önermektedir. Hedef segmentin büyüklüğü için henüz bir sayı bulunmamıştır.

## Rakipler
Bilgiler uygulama mağazası ve haber sayfalarındaki açıklamalardan alınmıştır; uygulamalar bizzat denenmemiştir.

| Rakip / alternatif | Ne sunuyor | Kamera ile geri bildirim | Zayıf yönü |
|---|---|---|---|
| [Fingerspelling.xyz](https://www.dezeen.com/2021/08/27/fingerspelling-xyz-app-learn-sign-language-alphabet-design/) | ASL alfabesi, oyunlaştırılmış, web kamerası | Var | ASL; Türk İşaret Dili yok |
| [SignScribe](https://apps.apple.com/app/id6474526925) | ASL alfabesi, quiz, kamera ile deneme | Var (J ve Z hariç) | ASL; iPhone |
| [TeachMeSign](https://apps.apple.com/us/app/-/id6736827510) | ASL video kütüphanesi ve "Sign Check" modu | Var | 37 işaretle sınırlı (açıklamada belirtilen sayı); ASL |
| [Turkcell İşaret Dilim](https://www.tamindir.com/indir/isaret-dilim/amp/) | Türkçe çeviri, sözlük, eğitim videoları | Açıklamada belirtilmemiş | Video ve sözlük ağırlıklı görünüyor |
| [Sesim Elim](https://apps.apple.com/tr/app/sesim-elim/id1596642299?l=tr) | Türk İşaret Dili eğitimi ve sözlük | Açıklamada belirtilmemiş | Yalnızca iPhone |
| [Halk eğitim ve belediye kursları](https://yerel-haberler.haberturk.com/tekirdag-haberleri/tekirdagda-ucretsiz-turk-isaret-dili-kursu-aciliyor-119524226) | Yüz yüze Türk İşaret Dili kursu, ücretsiz | Eğitmen geri bildirimi | Yer ve saate bağlı |

## İşaretle'nin farkı
Kamera ile harf geri bildirimi veren uygulamalar mevcuttur ve çoğu ASL odaklıdır. İşaretle'nin hedeflediği fark: Türkiye'deki kurumlara (belediye, hastane, okul) yönelik lisans modeli ve Türk İşaret Dili verisiyle genişletme. Mevcut prototip ASL ile yapılmıştır; TİD desteği gelecek çalışmadır.

## SWOT
- **Güçlü:** Anında geri bildirim; GPU gerektirmeyen, 1 MB'tan küçük hafif model.
- **Zayıf:** ASL kullanıldı (Türk İşaret Dili değil); yalnızca sabit harfler; eğitim verisi 3 kişiden; bağımsız testte %84,0 doğruluk.
- **Fırsat:** DSÖ'nün aile, öğretmen ve çalışanlara işaret dili öğrenmeyi önermesi; bulunan Türkiye uygulamalarının açıklamalarında kamera geri bildirimi geçmemesi; Türk İşaret Dili verisiyle genişletme imkânı.
- **Tehdit:** Kamera geri bildirimi veren ASL uygulamaları zaten var ve Nvidia gibi büyük şirketler bu alana giriyor; Türk İşaret Dili için yeterli açık veri bulmak zor olabilir.

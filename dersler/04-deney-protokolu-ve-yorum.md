# Ders 4 · Baştan sona gerçek bir docking araştırması: tasarım, deney ve bilimsel sonuç

Bu ders [Aşama 2 araştırmasını](../asama-2/RAPOR.md) temel alır; önceki derslerdeki 3KB0 pilotunun devamıdır. Bütün rakamlar deneyin kayıtlı çıktılarına dayanır.

## Genetikçi gözüyle
- Biyolojik problem, Sertan Çevik ve arkadaşlarının iki nohut türünde kuraklık yanıtı ve proteom farklılıklarını gösteren araştırmasıdır. ABA sinyal yolunu incelemek, bu biyolojik bağlam üzerinden bir moleküler mekanizma hipotezi seçmemizi sağlar.
- Hedefin doğru tanımı: Arabidopsis PYL2–ABA, 3KB0 ve 3KDI deneysel komplekslerinde test edildi; pyrabactin bağlanmış 3NS2 ayrı ligand kontrolüdür. Nohut dizisinin kimliği araştırıldı, fakat nohut model koordinatı edinilemediği için nohut dockingi yapılmadı.
- Bir amino asidin liganda 4 Å yakın olması yalnızca geometrik temastır; bağ türü, bağlanma kinetiği veya aktivite ölçümü değildir. Bağlanma ve reseptör işlevi ayrı kanıt ister.

## Bilgisayar mühendisi gözüyle
1. PDB'den A zinciri seç; solventleri ve kristal ligandı çıkar. Atom konumu ve kimliklerini koru.
2. CCD CIF/SDF ile ligand kimyasını kur. Nötr ABA ile karboksilat girişlerini ayrı hazırla; PDBQT indeks eşlemesini sakla.
3. Vina grid merkezi/kenarları, skor, 4 tohum, arama bütçesi sabit. İlk poz ve en yakın poz ayrı çıktılardır.
4. Ham PDBQT'den atom koordinatlarını oku. Eşdeğer oksijen gibi atom permütasyonları için graf simetrisini dikkate al. Ligandı kristale ayrıca hizalama.
5. R ile çalışma tabloları, medyan ve dağılımlar; geometrik sıralama hataları.
6. Bağımsız NetworkX doğrulama: tüm pozların RMSD'si, enerjisi ve kristal temasları farklı uygulamada yeniden hesaplanır. Girdi manifesti ve sonuç CSV'leri korunur.

## Bağlantı
Hidrojeni ve formal yükü yanlış hazırladığımızda optimizasyon bambaşka bir konformasyona yönlenebilir. Ancak Vina'nın skorunda kısmi yükler doğrudan kullanılmaz; bu yüzden nötr/anyon giriş farkını gerçek çözelti afinitesi farkı diye yorumlamıyoruz. Doğru kimya, doğru skorlama ve doğru algoritmik doğrulama bir zincirdir.

## Uygulama alıştırması (gerçek sonuçlar)

[run_summary.csv](../asama-2/outputs/run_summary.csv) dosyasını okuyun:

```r
x <- read.csv("../asama-2/outputs/run_summary.csv")
aggregate(rmsd_top1_A ~ arm, x, median)
x$rmsd_top1_A <= 2
subset(x, rmsd_top1_A > 2 & rmsd_best_A <= 2)
```

1. Bir pozun skoru çok düşük olsa bile geometrik olarak neden yanlış olabileceğini, ilk poz >2 Å ama en iyi dönen poz ≤2 Å olan satırlardan açıklayın.
2. Aynı tohum ve yapıdaki nötr/anyon farkını hesaplayın. Sonuç başka bir kristalde değişiyor mu?
3. Dizi hizalamasında 13 kristal temas rezidüsünün nohut proteinindeki kimliklerini bulun. Neden bu durum nohutun bağlanma pozunun deneysel kanıtı değildir?
4. PDB 9LED LINK satırlarını inceleyin. Kovalent LYS–P6F bağında standart Vina protokolünü uygulamanın kimyasal hatasını açıklayın.
5. Dört tohumun dört bitki anlamına gelmediğini, biyolojik tekrar ile hesaplamalı tekrarı ayırarak tartışın.

[Tam rapor](../asama-2/RAPOR.md) · [Yeniden üretim](../asama-2/README.md) · [R analiz kodu](../asama-2/analyze.R).

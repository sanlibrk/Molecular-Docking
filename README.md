# Moleküler Docking | Bitkide kuraklık sinyali

**Araştırma sorusu:** *Arabidopsis thaliana* ABA reseptörü PYL2’nin deneyde gözlenen absisik asit (ABA) bağlanma pozu, moleküler docking ile ne ölçüde yeniden elde edilebilir?

## Çalışmanın dayanağı

Sertan Çevik ve arkadaşlarının [iki nohut türünde kuraklık yanıtı ve yaprak proteomu çalışması](https://pubmed.ncbi.nlm.nih.gov/30837371/) biyolojik bağlamı sağlıyor. Bu proje nohut makalesinin tekrarı değil: yapısal yöntem, deneysel referansı olan model bitki *Arabidopsis* üzerinde sınandı. Sonuç, nohut proteomunda ABA reseptörü etkinliğinin veya kuraklık direncinin kanıtı sayılmayacak.

## Veri ve değerlendirme

- [RCSB PDB 3KB0](https://www.rcsb.org/structure/3KB0): ABA bağlı PYL2; ana yeniden yerleştirme deneyi ve kristal poz referansı.
- [RCSB PDB 3KAZ](https://www.rcsb.org/structure/3KAZ): ligandsız PYL2; aynı protokolün referans yapıdan bağımsızlığını sorgulamak için ayrı, keşifsel karşılaştırma. İki yapıdaki cep geometrisi ve zincir seçimi çalışmada ayrı belgelendi.
- [AutoDock Vina](https://autodock-vina.readthedocs.io/): poz üretimi. R: sonuç tablosu, tekrarlara göre dağılımlar ve şekiller.
- Birincil ölçüt: en üst sıradaki pozun kristal poza göre, ağır atomlar ve eşdeğer atomlar gözetilerek hesaplanan RMSD’si. En iyi geometrik poz ayrıca raporlandı; algoritmanın kendi skoruyla karıştırılmayacak. Sabit protokolle farklı tohumlar kullanıldı ve tüm tekrarlar gösterildi. Bağlı referans pozdan belirlenen cep ile yapılan deney, kör bağlanma yeri keşfi değildir. Docking skoru deneysel bağlanma afinitesinin yerini tutmaz.


## Aşama 2 · Gerçek, baştan sona moleküler docking (30 Aralık 2026)

Önceki pilotun devamı olarak, üç deneysel PYL2 yapısında (3KB0, 3KDI ve 3NS2), ABA'nın iki protonasyon varsayımı ve pyrabactin kristal kontrolüyle **20 gerçek AutoDock Vina koşusu, 180 poz** üretildi. Ham koordinatların tamamı bağımsız olarak doğrulandı; R 4.5.0 ile sonuç tabloları ve dört bilimsel şekil oluşturuldu.

| Kol | İlk poz ≤ 2 Å | En az bir poz ≤ 2 Å | Medyan ilk RMSD |
|---|---:|---:|---:|
| 3KB0, ABA anyon | 0/4 | 0/4 | 2,199 Å |
| 3KB0, ABA nötr | 1/4 | 4/4 | 4,181 Å |
| 3KDI, ABA anyon | 0/4 | 0/4 | 2,683 Å |
| 3KDI, ABA nötr | 4/4 | 4/4 | 0,436 Å |
| 3NS2, pyrabactin | 0/4 | 0/4 | 3,736 Å |

**Ana çıkarım:** Ligand kimyası, reseptör konformasyonu ve puanlama/arama ayrımı önemlidir. 3KDI nötr varsayımında güçlü geometrik geri kazanım görüldü; 3KB0 nötr varsayımında yakın pozlar bulunmasına rağmen çoğu ilk sıraya seçilmedi. Bu durum nötr ABA'nın biyolojik afinitesinin daha yüksek olduğunu kanıtlamaz. Nohut PYL2 dizi hizalamasında 13/13 kristal temas amino asidi korundu; nohut model koordinatı edinilemediğinden nohut dockingi yapılmadı.

- **[Tam akademik çalışma: ne yaptık, nasıl yaptık, sonuç ne?](asama-2/RAPOR.md)**
- [Kurulum ve yeniden üretim](asama-2/README.md) · [Her koşunun tablosu](asama-2/outputs/run_summary.csv) · [180 poz ölçümü](asama-2/outputs/pose_metrics.csv) · [Bağımsız doğrulama](asama-2/outputs/verification.json) · [Ham koordinatlar](asama-2/archives/) · [Nohut dizisi karşılaştırması](asama-2/outputs/chickpea-sequence/summary.json)

![Aşama 2: İlk ve en yakın pozların ölçümü](asama-2/figures/rmsd.svg)

## Çalışmanın bilimsel akışı

1. **Araştırma sorusu ve literatür.** [Sertan Çevik’in çalışmaları ve PYL2–ABA kaynakları](docs/literatur-incelemesi.md).
2. **Girdiler ve protokol.** Referans yapı, protein zinciri, ligand kimyası, arama kutusu ve kayıt altına alınan ayarlar.
3. **Çalıştırma ve doğrulama.** Poz üretimi, ağır atom RMSD’si, temas denetimi ve eşleştirilmiş arama bütçesi karşılaştırması.
4. **Analiz ve yayın.** Ham ölçüm, R ile tablolar ve grafikler, akademik rapor ile ders sunumu.

## Bulgular

Aynı sekiz tohumla yapılan **16 gerçek AutoDock Vina koşusunda** tek deneysel değişken arama bütçesiydi. RMSD ölçümleri, ligand ayrıca hizalanmadan, ortak protein koordinat çerçevesinde yapıldı.

| Ölçüt | A · exhaustiveness 4 | B · exhaustiveness 16 |
|---|---:|---:|
| İlk pozun medyan RMSD’si | 2,199 Å | 2,205 Å |
| İlk poz ≤ 2 Å | 0 / 8 | 0 / 8 |
| Döndürülen pozlardan en az biri ≤ 2 Å | 0 / 8 | 0 / 8 |
| Medyan arama süresi | 6,56 sn | 26,31 sn |

**Bu pilotta arama bütçesini artırmak doğruluğu iyileştirmedi.** Tohum bazında medyan B−A RMSD farkı +0,006 Å; eşleştirilmiş medyan süre oranı 4,13×. Süreler izole bir donanım kıyası değil, arama çağrısının gözlenen duvar saati süresidir. Ayrı ABA’sız PYL2 (3KAZ) kontrolünde üç ilk pozun, 3KB0 ABA referansına göre medyan RMSD’si 6,336 Å çıktı; bu, 3KAZ için deneysel ABA konumu ölçümü değildir.

[Ham pozlar ve parametreler](data-run/) · [16 koşunun tablosu](data-run/run_summary.csv) · [144 pozun doğrulaması](data-run/verification.json) · [R çıktıları](r-results/) · [Ayrı 3KAZ kontrolü](apo-run/)

![Eşleştirilmiş RMSD ve süre sonuçları](figures/paired.png)

## Rapor, sunum ve yeniden üretim

- **[Akademik rapor PDF](report/PYL2-ABA-Akademik-Rapor.pdf)** · [GitHub’da metin olarak oku](report/PYL2-ABA-Akademik-Rapor.md)
- **[16 slaytlık sunum PDF](deck/Molekuler_Docking_PYL2_ABA_Sunum.pdf)** · [Konuşma notları](deck/Sunum_Konusma_Notlari.md)
- **[Görselli öğrenme rehberi PDF](handbook/Molekuler_Docking_Ogrenme_Rehberi.pdf)** · [Kurulum ve deney komutları](docs/yurutme.md)
- [Python çalıştırıcı](pilot.py) · [Bağımsız RMSD denetimi](verify_pilot.py) · [R analiz kodu](analysis/analyze.R) · [Kristal ve tahmin: 2B izdüşüm](figures/poses.png)

## Kavramlar, algoritma ve uygulama

**Ders düzeni:** Her konu iki açıdan ele alınıyor: *Genetikçi gözüyle* biyolojik soru ve kanıt; *bilgisayar mühendisi gözüyle* veri temsili, algoritma, doğrulama ve hata kaynakları. Bir kısa **Bağlantı** notu, teknik kararın biyolojik yorumu nasıl etkilediğini gösterecek.

- [Ders 1 · Docking mantığı, algoritma, yazılım akışı ve R alıştırması](dersler/01-docking-mantigi-ve-R.md)
- [Ders 2 · Vina algoritması, mimari ve alternatifler](dersler/02-algoritma-mimari-alternatifler.md)
- [Ders 3 · Kristal referans, terminal pilotu, RMSD ve eşleştirilmiş A/B](dersler/03-pilot-dogrulama-ve-ab.md)

- [Ders 4 · Baştan sona gerçek bir docking araştırması](dersler/04-deney-protokolu-ve-yorum.md)

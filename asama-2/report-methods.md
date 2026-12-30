# Aşama 2 — Kuraklık sinyalinde PYL2: kristal yeniden yerleştirme, ligand hazırlığı ve nohuta aktarılabilirlik

**Tarih:** 30 Aralık 2026  
**Çalışma türü:** Açık deneysel yapı verileri üzerinde hesaplamalı, tekrar edilebilir yöntem doğrulaması; yeni ıslak laboratuvar deneyi değildir.  
**Önceki çalışma:** [Aşama 1: 3KB0 ABA pilotu](../README.md).

## 1. Araştırmanın biyolojik gerekçesi

Sertan Çevik, Gürler Akpınar, Aytunç Yıldızlı, Murat Kasap, Kübra Karaosmanoğlu ve Serpil Ünyayar'ın 2019 tarihli Journal of Biosciences araştırması, kuraklığa daha dayanıklı yabani nohut *Cicer reticulatum* ve daha duyarlı kültür nohutu *Cicer arietinum* örneklerini fizyolojik ve proteomik olarak karşılaştırmıştır. Kuraklık koşullarında her iki türde kök boyu ve yaprak su içeriği azalmış, prolin birikimi artmıştır. Yazarlar 24 farklı düzeyde temsil edilen proteini kütle spektrometrisi ile tanımlamış; fotosentez/enerji mekanizmaları ile ilişkili farklılıkları, glutamin sentetaz ve sitozolik fruktoz-bisfosfat aldolazın (FBA) önemini tartışmıştır. [Makalenin DOI kaydı](https://doi.org/10.1007/s12038-018-9836-4), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30837371/).

**Bu araştırmada neden ABA?** Absisik asit (ABA) su stresi yanıtının önemli bir sinyal molekülüdür. *Arabidopsis thaliana*'da ABA, PYR/PYL reseptörleri aracılığıyla PP2C fosfatazlarının aktivitesinin düzenlenmesine katılır. Fizyoloji → hormon sinyali → reseptör yapısı → protein-ligand bağlanma modeli bağlantısı böyle kurulur. [Melcher ve ark., 2009, Nature](https://doi.org/10.1038/nature08613) ve [Yin ve ark., 2009, Nature Structural & Molecular Biology / 3KDI](https://www.rcsb.org/structure/3KDI) deneysel yapı gerekçesidir.

Bu çalışma Çevik'in proteomik deneyini yeniden üretmez; PYL2'nin Çevik'in 24 proteini arasında yer aldığını iddia etmez. İki türün kuraklık dayanıklılığı farkına açıklama getirdiğimiz de söylenemez. İleride deneysel olarak sınanabilecek, hesaplamalı yöntemin güvenilirliğini araştıran bir moleküler köprü kuruyoruz.

### Makaleden doğrudan seçilebilecek FBA neden standart Vina koluna eklenmedi?

Çevik ve arkadaşlarının tartıştığı sitozolik FBA'ya biyolojik olarak daha yakın bir yapı taraması da yaptık. Pirinç sitozolik FBA1, [9LED](https://www.rcsb.org/structure/9LED), 2,20 Å, P6F (fruktoz-1,6-bisfosfat) içerir. İndirilen gerçek PDB dosyasının iki **LINK** satırında A zincirindeki LYS225 NZ–P6F C2 bağ uzunluğu 1,43 Å, B zincirindeki 1,38 Å olarak kayıtlıdır. Yapı kovalent ara ürün içerir; ligandı sanki serbest ve non-kovalent bağlanmış gibi ayırıp Vina ile geri koymak kimyasal olarak aynı problemi çözmez. Ayrıca pirinç yapısını doğrudan nohut yapısı sayamayız. Bu adayın reddi olumsuz bir sonuç değil, doğru yöntem seçimi örneğidir. Gelecek aşamada FBA için kovalent reaksiyon modellemesi, Schiff bazı kimyası, fosfat grubu iyonlaşması ve oligomerik durum ayrı doğrulama gerektirir. 9LED koordinatı yalnızca bu yapısal denetimde kullanıldı; **FBA docking sonucu yoktur**.

## 2. Sorular, deneme deseni ve önceden sabitlenen ölçütler

Önceki 3KB0–ABA pilotunda exhaustiveness 4 → 16 artsa bile ilk sıradaki veya dönen en iyi geometride 2 Å eşiği geçilemedi (0/8). Bu defa yalnızca daha çok arama yapmak yerine, hazırlanmış ligandın kimyasal durumu ve deneysel yapının seçiminin sonucu değiştirip değiştirmediği sorgulandı.

- **H1 (hazırlama duyarlılığı):** Aynı kristal ve aynı tohum altında ABA'nın iki protonasyon varsayımı, referans poza dönüş ve sıralama açısından farklı sonuç verebilir. Nötr ABA'nın daha iyi çıkacağı önceden varsayılmadı.
- **H2 (yapı sağlamlığı):** ABA bağlanmış iki bağımsız kristal, aynı hesaplamalı protokol için benzer veya farklı geometrik geri kazanım gösterebilir.
- **H3 (başka kimya):** Aynı PYL2 ailesinde farklı bir kristal ligand olan pyrabactin (PYV) geri kazanımı, ilk modeldeki zorluğun tüm ligandlara genellenip genellenemeyeceğini sınar. PYV geometrik kristal kontrolüdür, negatif biyolojik bağlanma kontrolü değildir. PYV'nin PYL2 bağlamındaki göreli duyarsızlık/antagonizm ayrımı için Yuan ve ark. [JBC 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2937922/) okunmalıdır.

| Kol | Deneysel yapı, zincir | Ligand | Formal yük | Tekrar |
|---|---|---|---:|---:|
| A | 3KB0 A | A8S (ABA), karboksilat | -1 | 4 |
| B | 3KB0 A | A8S (ABA), karboksilik asit | 0 | 4 |
| C | 3KDI A | A8S (ABA), karboksilat | -1 | 4 |
| D | 3KDI A | A8S (ABA), karboksilik asit | 0 | 4 |
| E | 3NS2 A | PYV (pyrabactin), nötr | 0 | 4 |

Her kolda aynı tohumlar: 11, 22, 33, 44. Tohumların rolü rastgele başlangıçların etkisini değerlendirmek, biyolojik tekrar oluşturmak değildir. Her tohumda bütün kolları koşturduk; işlerin gönderim sırası düz/ters dönüşümlüydü. İlk koşular seri olarak, kalanlar hesaplama süresini kısaltmak için 2 ve 4 ayrı süreçte yürütüldü. Her Vina çağrısının cpu=1 ayarı, tohum, arama bütçesi ve diğer parametreleri değişmedi; yarıda kesilen tamamlanmamış işler baştan çalıştırıldı, biten işler tekrar sayılmadı. Duvar saati süreleri bu yüzden koşullar arasında hız kıyasına uygun değildir. 20 bağımsız Vina çağrısı. Bu çalışma tek faktörlü eski pilotun devamı olmakla birlikte E kolu ayrı kimyasal referanstır. Receptor değişimi ile ligand türü E'de birlikte değişir; ligand türünün nedensel etkisi ayrıştırılamaz. A-B ve C-D karşılaştırması ayrı ayrı, eşleştirilmiş tanımlayıcı olarak yapılır.

**Birincil son nokta:** skora göre ilk pozun, ağır atomlar ve moleküler simetri dikkate alınarak kristal koordinatlarına göre RMSD ≤2 Å olması. **İkincil:** dönen pozlar arasında en düşük RMSD, kristal temaslarının geri kazanılması, skor, poz sayısı ve süre. Birincil eşiği sonuca bakıp değiştirmedik. Sıralama ve arama sorunu ayrımı: en iyi geometri ≤2, ilk poz >2 ise yakın poz bulunmuş ama skorlama sıralamamıştır. Her iki değer >2 ise raporlanan pozlar arasında eşik sağlanmamıştır; bunun arama, hazırlık, rijit yapı veya puanlama kaynaklı olduğunu tek başına kanıtlayamayız.

## 3. Gerçek kaynak veriler ve seçim

| PDB | Tür | Yöntem | Çözünürlük (PDB başlığı) | Ligand | Seçim |
|---|---|---|---:|---|---|
| [3KB0](https://www.rcsb.org/structure/3KB0) | *A. thaliana* | X-ışını | 1,95 Å | A8S A189 | Önceki pilotla bağ |
| [3KDI](https://www.rcsb.org/structure/3KDI) | *A. thaliana* | X-ışını | 2,38 Å | A8S A191 | İkinci bağımsız ABA yapısı |
| [3NS2](https://www.rcsb.org/structure/3NS2) | *A. thaliana* | X-ışını | 1,63 Å | PYV A191 | Yüksek çözünürlüklü başka ligand |
| [3NR4](https://www.rcsb.org/structure/3NR4) | *A. thaliana* | X-ışını | 2,01 Å | PYV | Ön taramada, seçilen A zincirindeki birden fazla eksik yan zincir nedeniyle 3NS2 kullanıldı; docking yapılmadı |
| [9LED](https://www.rcsb.org/structure/9LED) | *O. sativa* Japonica | X-ışını | 2,20 Å | P6F | Kovalent LINK nedeniyle hariç |

Ligand biyolojik yapıya göre modelden ayrılır; yapıdaki ligand koordinatları yalnızca geometrik referans ve tanımlı cep merkezini hesaplamak için kullanıldı. Bu nedenle yöntem **redocking**; serbest/kör docking ile yeni cebin bulunması değil. Kristal atom koordinatları PDB'den, ideal kimyasal yapı ve atom bağları CCD CIF/SDF dosyalarından alındı. Tüm indirilen kaynaklar SHA-256 ile kayıtlıdır. PDB kaynak verileri [wwPDB CC0](https://www.wwpdb.org/about/usage-policies).

## 4. Reseptör ve ligand hazırlığı: adım adım

1. Python ile PDB'de A zinciri ATOM kayıtları ayrıldı. HETATM ligand, kristal suları ve diğer moleküller docking reseptörüne dahil edilmedi. Eksik uç bölgeler ve rijit cep varsayımı sınırlama olarak tutuldu; eksik yan zincirli bir yapı tercih edilmedi. 3NS2'nin A zincirinde üç alternatif yan zincirin ortalama occupancy değeri en yüksek konformasyonu seçildi: SER48 A, TYR63 A, SER89 B. PYV A zincirindeki kristal referansının occupancy değeri 0,62; tek konumu kesin tam-occupancy sonuç gibi yorumlamadık. 
2. Kristal referans ligand ağır atom kimlikleri CCD ideal koordinatlarıyla SDF atom sırasına birebir eşleştirildi. ABA 19, pyrabactin 22 ağır atom. Element eşleştirmesi (BR/Br) büyük/küçük harften bağımsız tutuldu. Aynı atom kimliği farklı hesaplama formatında doğru okunmadan RMSD anlamlı olmaz.
3. Kristal poz giriş konformasyonu olarak kullanılmadı. RDKit **ETKDGv3** (tohum 2026) ile her ligand için bağımsız 3B konformer oluşturuldu; **MMFF** ile geometri optimizasyonu yapıldı. ABA'nın karboksilik asit grubunda nötr ve bir proton kaybetmiş karboksilat kimyası oluşturuldu. Nötr PYV, aynı optimizasyon hattından geçti.
4. Meeko 0.7.1 reseptör PDBQT'sini atom türleri ve hidrojenlerle oluşturdu; ligand PDBQT'si atom indeks haritası, torsiyon ağacı ve formal kimya üzerinden hazırlandı. Her reseptörün ağır atom sayısı: 3KB0 1.395, 3KDI 1.433, 3NS2 1.434. Ligand yük varsayımı model seçimine duyarlılık testidir; Vina kısmi yükleri doğrudan Coulomb teriminde kullanmaz, hidrojen bağ verici/alıcı sınıfları ve geometri değişebilir. [Vina FAQ](https://autodock-vina.readthedocs.io/en/stable/faq.html).
5. Arama kutusu (20×20×20 Å) merkezleri, sırasıyla 3KB0 (25,659; -20,584; -12,907), 3KDI (4,097; 32,034; 12,991), 3NS2 (9,425; -2,711; 20,636). Her yapı kendi deneysel koordinat sistemini korur. Kutu kenarları Angstrom, grid spacing 0,375 Å. Kutuyu sonuçlara göre değiştirmedik.
6. Vina 1.2.7, sf_name=vina, exhaustiveness=8, cpu=1, en çok 9 poz, min_rmsd=1 Å, energy_range=5 kcal/mol; haritalar her çağrıda üretildi. Süre yalnızca dock() çağrısının gözlenen duvar saati, donanım benchmark'ı değildir.

## 5. Algoritmanın arka planı ve R değerlendirmesi

Genetikçi açısından gerçek molekülün nerede/nasıl bağlandığını öğrenmek, biyokimyasal kanıt değildir; yapısal hipotez üretmektir. Bilgisayar mühendisi açısından ligandın dönme/yer değiştirme ve torsiyon parametreleri bir arama uzayı oluşturur. Vina rastgele perturbasyonlar ve BFGS yerel optimizasyonuyla aday geometri arar, seçer, kümeler, puanlar. Hidrofobik ve H-bağı gibi ampirik terimler bağlanma tahmininde rol alır; skor doğrudan deneysel ΔG veya Kd değildir. [Trott & Olson (2010)](https://doi.org/10.1002/jcc.21334), [Eberhardt ve ark. (2021)](https://doi.org/10.1021/acs.jcim.1c00203). 

RMSD = min sqrt(Σ||rᵢ − pπ(i)||² / N); π aynı element ve atom bağlantıları korunarak izin verilen atom permütasyonlarıdır. Kristal ve docking aynı reseptör çerçevesinde; ligandı kristale ayrıca döndürmek veya ötelemek yoktur. Aba karboksilat oksijenlerinin, PYV sulfonil oksijenlerinin simetrik değişiminin yanlış cezalandırılmamasına dikkat edilir. Kullandığımız RMSD element/bağlantı grafiğine dayanır; stereokimya ve bağ düzeni girişte korunur, metrikte rezonans eşdeğerliği için bağ türüne göre ayrı ayrım yapılmaz. Doğrulamada program ayrı NetworkX automorfizma enumerasyonu ile aynı RMSD ve temasları hesaplar; kristal–kristal 0, 5 Å paralel öteleme endüktif sınaması 5 Å döndürmelidir. Vina'nın kendi çıkışındaki best-mode RMSD sütunu bu kristal RMSD değildir.

Temas: eğer herhangi bir ligand ağır atomunun herhangi bir reseptör ağır atomuna uzaklığı ≤4 Å ise o amino asit temas kümesinde sayılır. Jaccard (|tahmin∩kristal| / |tahmin∪kristal|) 0–1 aralığındadır. Temas bir olası yakınlık ölçüsüdür; her yakın teması H-bağı veya tuz köprüsü olarak sınıflandırmadık. R ile dört seed medyanı, IQR, tüm aralıklar, eşleştirilmiş farklar, başarı sayıları ve binom %95 kesin aralıkları hesaplanır. n=4 küçük olduğu için istatistiksel güç düşüktür. Binom aralıkları hesaplama tohumları için tanımlayıcıdır, bitki popülasyonuna genellenemez.


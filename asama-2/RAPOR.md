# Aşama 2 — Kuraklık sinyalinde PYL2: kristal yeniden yerleştirme, ligand hazırlığı ve nohuta aktarılabilirlik

**Tarih:** 30 Aralık 2026  
**Çalışma türü:** Açık deneysel yapı verileri üzerinde hesaplamalı, tekrar edilebilir yöntem doğrulaması; yeni ıslak laboratuvar deneyi değildir.  
**Önceki çalışma:** [Aşama 1: 3KB0 ABA pilotu](../README.md).


## Özet · Ne yaptık, ne bulduk?

Kuraklık sinyaliyle ilişkili PYL2 reseptörünün üç gerçek X-ışını yapısında iki farklı ABA hazırlığı ve pyrabactin üzerinden 5 kol × 4 tohum = 20 AutoDock Vina koşusu çalıştırdık; 180 pozun tamamını bağımsız biçimde doğruladık. Eski 3KB0 anyon pilotunun yaklaşık 2,199 Å medyan ilk RMSD ve 0/4 başarı ile tekrarlandı. Fakat farklı bir ABA bağlı kristal yapı olan 3KDI'de nötr girişle 4/4 ilk poz 2 Å sınırını geçti; medyan 0,436 Å ve kristal temas Jaccard medyanı 0,867. 3KB0 nötr girişte 4/4 koşuda yakın poz bulunduğu halde ilk sıra yalnızca 1/4 oranında doğru geometriyi verdi (medyan en iyi 0,827 Å, ilk 4,181 Å). 3KDI anyon ve 3NS2 PYV ilk pozları 0/4 ve 0/4 başarı gösterdi.

**Ana sonuç:** Daha gerçekçi poz üretmek sadece arama sayısını artırmakla çözülmüyor; reseptörün kristal konformasyonu, ligand hazırlığı ve sıralama arasındaki ilişki belirleyici. Bu veride nötr ABA varsayımı 3KDI için açıkça yararlı, 3KB0 içinse aramanın yakın poz bulmasını sağlarken sıralama sorununu ortadan kaldırmıyor. Nötr varsayımın fizyolojik olarak doğru olduğunu veya daha güçlü biyolojik bağlanma verdiğini iddia edemeyiz; score ve geometri farklıdır. Toplam 5/20 ilk poz eşiği geçti, 3/20 koşuda doğruya yakın bir poz bulunmuş olsa da ilk sıraya seçilmedi, 12/20 koşu bütün dönen pozlarla başarısız oldu.

Nohut PYL2 gerçek referans dizisinde kristal ABA'nın 13 temas amino asidinin tamamını koruyan eşleşmeler görüldü. Bu, Sertan hocanın kuraklık çalışmasına hipotez düzeyinde bir köprü sağlar. Nohut 3B koordinatları edinilemediği için nohut üzerinde docking yapılmadı. Sonuçlarımız deneysel nohut afinitesi veya kuraklık dayanıklılığı kanıtı değildir.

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



## 6. Gerçek sonuçlar

20 deney çağrısı tamamlandı ve toplam **180** ham poz kaydedildi. Ayrı NetworkX denetim programı tüm 20 koşuyu ve 180 pozun kristal RMSD, Vina skor ve temaslarını ham PDBQT'den yeniden hesapladı; maksimum RMSD farkı 1.78e-15 Å, skor farkı 0.00e+00 kcal/mol, temas Jaccard farkı 0.00e+00. Eşik değerlendirmesi yuvarlanmamış değerlerle yapıldı. [Doğrulama JSON](outputs/verification.json).

### 6.1 Beş kolun önceden tanımlanmış birincil ve ikincil sonuçları

| Kol | İlk poz ≤2 Å | Dönen en az bir poz ≤2 Å | Medyan ilk RMSD (Å) | Medyan en iyi RMSD (Å) | İlk poz RMSD aralığı (Å) | Medyan skor (kcal/mol) | Medyan temas Jaccard |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3KB0 ABA(-) | 0/4 | 0/4 | 2,199 | 2,199 | 2,197–2,207 | -8,28 | 0,444 |
| 3KB0 ABA(0) | 1/4 | 4/4 | 4,181 | 0,827 | 1,880–4,200 | -8,28 | 0,444 |
| 3KDI ABA(-) | 0/4 | 0/4 | 2,683 | 2,250 | 2,672–2,707 | -8,20 | 0,579 |
| 3KDI ABA(0) | 4/4 | 4/4 | 0,436 | 0,436 | 0,417–0,469 | -8,15 | 0,867 |
| 3NS2 PYV(0) | 0/4 | 0/4 | 3,736 | 2,672 | 3,735–3,748 | -8,94 | 0,583 |

**Doğru okuma:** 2 Å eşiği bir yöntem doğrulama ölçütüdür; yüzdeye dönüştürülen tohum başarıları biyolojik bağlanma olasılığı değildir. Her poz ayrı biyolojik gözlem değildir. Bütün koşu ve poz tabloları açık, dolayısıyla en iyi örneği seçip kötü sonuçları saklamak mümkün değildir.

![İlk ve en iyi pose RMSD karşılaştırması](figures/rmsd.svg)

### 6.2 Tüm tohumlar: sonucu tek medyana gizlemeden inceleme

| Kol | Tohum | Poz sayısı | Skor (ilk) | İlk RMSD (Å) | En iyi RMSD (Å) | En iyi sıra | İlk poz ≤2 Å | Temas Jaccard | Süre (sn) |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 3KB0 ABA(-) | 11 | 9 | -8,28 | 2,197 | 2,197 | 1 | Hayır | 0,444 | 46,9 |
| 3KB0 ABA(0) | 11 | 9 | -8,29 | 4,170 | 0,827 | 4 | Hayır | 0,444 | 50,1 |
| 3KDI ABA(-) | 11 | 9 | -8,20 | 2,680 | 2,104 | 4 | Hayır | 0,579 | 41,0 |
| 3KDI ABA(0) | 11 | 9 | -8,12 | 0,451 | 0,451 | 1 | Evet | 0,867 | 51,4 |
| 3NS2 PYV(0) | 11 | 9 | -8,94 | 3,737 | 2,650 | 3 | Hayır | 0,583 | 86,5 |
| 3NS2 PYV(0) | 22 | 9 | -8,94 | 3,748 | 2,683 | 3 | Hayır | 0,583 | 55,9 |
| 3KDI ABA(0) | 22 | 9 | -8,15 | 0,469 | 0,469 | 1 | Evet | 0,867 | 41,4 |
| 3KDI ABA(-) | 22 | 9 | -8,22 | 2,707 | 2,330 | 9 | Hayır | 0,579 | 34,0 |
| 3KB0 ABA(0) | 22 | 9 | -8,27 | 4,192 | 0,828 | 3 | Hayır | 0,444 | 40,9 |
| 3KB0 ABA(-) | 22 | 9 | -8,31 | 2,207 | 2,207 | 1 | Hayır | 0,421 | 31,9 |
| 3KB0 ABA(-) | 33 | 9 | -8,29 | 2,200 | 2,200 | 1 | Hayır | 0,444 | 31,5 |
| 3KB0 ABA(0) | 33 | 9 | -8,31 | 4,200 | 1,223 | 4 | Hayır | 0,444 | 45,7 |
| 3KDI ABA(-) | 33 | 9 | -8,21 | 2,685 | 2,468 | 2 | Hayır | 0,579 | 37,2 |
| 3KDI ABA(0) | 33 | 9 | -8,16 | 0,420 | 0,420 | 1 | Evet | 0,867 | 41,1 |
| 3NS2 PYV(0) | 33 | 9 | -8,95 | 3,735 | 2,661 | 3 | Hayır | 0,583 | 53,4 |
| 3NS2 PYV(0) | 44 | 9 | -8,93 | 3,735 | 2,980 | 3 | Hayır | 0,583 | 53,2 |
| 3KDI ABA(0) | 44 | 9 | -8,15 | 0,417 | 0,417 | 1 | Evet | 0,867 | 38,7 |
| 3KDI ABA(-) | 44 | 9 | -8,18 | 2,672 | 2,170 | 6 | Hayır | 0,579 | 30,9 |
| 3KB0 ABA(0) | 44 | 9 | -8,17 | 1,880 | 0,827 | 4 | Evet | 0,625 | 41,5 |
| 3KB0 ABA(-) | 44 | 9 | -8,26 | 2,198 | 2,198 | 1 | Hayır | 0,444 | 34,3 |

### 6.3 Ligand hazırlığı ve eşleştirilmiş farklar

Fark = nötr ABA ölçütü − anyon ABA ölçütü. RMSD farkı negatifse nötr hazırlık daha yakın poz üretmiş, pozitifse daha uzak üretmiştir. Yük varsayımının etkisi kristal yapıya göre kıyaslanır; Vina skorunda doğrudan elektriksel kısmi yük terimi olmadığı ve başlangıç konformeri farklı üretilebildiği unutulmamalıdır.

| Yapı | Medyan RMSD farkı (Å) | Medyan skor farkı (kcal/mol) | Medyan temas Jaccard farkı |
|---|---:|---:|---:|
| 3KB0 | 1,979 | 0,015 | 0,012 |
| 3KDI | -2,246 | 0,059 | 0,288 |

Toplam **5/20** koşuda skora göre ilk poz 2 Å ölçütünü geçti; **3/20** koşuda yakın geometri arama çıktısında yer aldı ama ilk sıraya gelmedi; **12/20** koşuda döndürülen pozların hiçbiri eşiği geçmedi. Bu üç grup birbirini dışlar. Geometri ile skorun aynı olmadığını gösteren koşuları özellikle incelemek gerekir. [Eşleştirilmiş tohum tablosu](r-results/charge-paired.csv).

Yakın geometrinin ilk sıraya gelmediği örnekler:
- 3KB0 ABA(0), tohum 11: ilk 4,170 Å, 4. sıra 0,827 Å.
- 3KB0 ABA(0), tohum 22: ilk 4,192 Å, 3. sıra 0,828 Å.
- 3KB0 ABA(0), tohum 33: ilk 4,200 Å, 4. sıra 1,223 Å.

![Her poz için Vina skoru ve kristal RMSD](figures/score-vs-rmsd.svg)

### 6.4 Bağlanma cebinin temasları ve somut yapılar

Kristal temasları ile ilk sıradaki hesaplamalı pozların örtüşmesi, RMSD'ye tamamlayıcı bir bilgi sağlar. Aynı cebin çok sayıda rezidüsüne yakın olmak doğru ligand yöneliminin garantisi değildir. [Her rezidünün tohumlara göre temas frekansı](r-results/contact-frequency.csv) incelenebilir.

![Kristal temas Jaccard değerleri](figures/contact-jaccard.svg)

Aşağıdaki görünüm önceden seçilen ilk tohum 11'i tüm beş kolda gösterir. Her yapı kendi kristal koordinat çerçevesinde; kristal ligandın ilk iki ana bileşen ekseninde 2B izdüşüm. Tahmin pozları ayrıca hizalanmadı. Çizgiler gerçek ligand ağır atom bağlantılarını temsil eder; bir protein kartunu veya moleküler dinamik simülasyonu değildir.

![Tohum 11 gerçek kristal ve Vina pozlarının izdüşümü](figures/seed11-real-poses.svg)

3B inceleme için [ham poz arşivleri](archives/) kullanılır: her koşuda PDBQT, her kolda kristal SDF, giriş ligand SDF/PDBQT, reseptör PDB/PDBQT ve atom haritası vardır. PDBQT'yi molekül görselleştirme aracında yüklerken Meeko atom eşleme kayıtlarını koruyun. H-bağ geometrisi ayrıca ölçülmeden H-bağı iddiası yapılmamalıdır.

## 7. Çalıştığımız nohut türüne veri temelli köprü

NCBI Gene [LOC101510806](https://www.ncbi.nlm.nih.gov/gene/101510806) nohut için PYL2 benzeri proteini anotasyon ile tanımlar; protein [XP_004498910.1](https://www.ncbi.nlm.nih.gov/protein/XP_004498910.1), UniProt [A0A1S2Y5M5](https://www.uniprot.org/uniprotkb/A0A1S2Y5M5/entry). Bu kayıt tahmin edilen genom anotasyonudur, Çevik'in proteomik ölçümünün parçası değildir. Gerçek UniProt FASTA dizisini indirdik (CC BY 4.0). Needleman–Wunsch hizalaması yaptık (eşleşme +2, farklı amino asit −1, boşluk −2).

- Gözlenen Arabidopsis kristal zinciri: 176 amino asit; nohut proteini: 189 amino asit.
- 173 hizalı amino asit çifti, dizi kimliği 74,0% (hizalı çiftler paydası; boşluklar dışarıda).
- Kristalde ABA'ya 4 Å içinde temas eden 13 rezidünün 13 konumu nohut dizisine eşleşti ve 13 tanesi aynı amino asit (100,0%).

| Arabidopsis kristal temas rezidüsü | Nohuttaki eşleşen konum | Nohut amino asidi | Aynı mı? |
|---|---:|---|---|
| LYS A  64 | 65 | K | Evet |
| VAL A  87 | 87 | V | Evet |
| PRO A  92 | 92 | P | Evet |
| ALA A  93 | 93 | A | Evet |
| SER A  96 | 96 | S | Evet |
| GLU A  98 | 98 | E | Evet |
| PHE A 112 | 112 | F | Evet |
| LEU A 121 | 121 | L | Evet |
| TYR A 124 | 124 | Y | Evet |
| GLU A 147 | 146 | E | Evet |
| VAL A 166 | 165 | V | Evet |
| VAL A 169 | 168 | V | Evet |
| ASN A 173 | 172 | N | Evet |

Bu sonuç, PYL2'yi nohut üzerinde gelecek araştırma için aday yapar; **3 boyutlu yapının, cep geometrisinin, ligand bağlanma afinitesinin veya kuraklık dayanıklılığının aynı olduğunu kanıtlamaz.** *C. reticulatum* için eşleştirilmiş, doğrulanmış bir PYL2 yapısı kullanılmadı; iki nohut türü karşılaştırması yapılmadı.

AlphaFold API, A0A1S2Y5M5 için v6 hesaplamalı model kaydı döndürdü. Modelin PDB ve CIF dosya istekleri HTTP 403, RCSB hesaplamalı veri alternatifi HTTP 404 döndürdüğü için **model koordinatı elde edilmedi; nohut yapısı üzerinde docking yapılmadı.** Dizi analizi ve model erişim sınırı [ham çıktıda](outputs/chickpea-sequence/summary.json) belgelenmiştir. Bu eksikliği yapay koordinatla doldurmadık.

## 8. Değerlendirme ve sonraki bilimsel karar

### Genetikçi gözüyle

ABA reseptörü ile bağlanma pozunu anlamak, kuraklık sinyal yolunun yapısal basamaklarından birini anlamaya yardımcı olabilir. Fakat bir molekülün kristal cebine benzer biçimde yerleştirilmesi PYL2'nin aktif olduğunu, PP2C'yi inhibe ettiğini veya bitkinin daha dayanıklı hale geldiğini göstermez. Pyrabactin örneği, bağlanma ve fonksiyonun ayrılmasının neden gerekli olduğunu gösterir. Çevik'in yaprak proteomu, osmolit birikimi, fotosentez ve biyokimyasal ölçümleri ile bu sonuç arasında ancak hipotez düzeyinde bağ kurulur.

### Bilgisayar mühendisi gözüyle

Doğru örnek seçimi, atom sırası ve stereokimya, reseptörün alternatif konumu, ligand hazırlığı, arama bütçesi ve stokastik tohumlar birbirinden ayrılmalıdır. Tek skor tablosu ile doğruluk değerlendirilemez. RMSD'nin bağımsız doğrulanması, başarısız pozların saklanması, küçük örneklem belirsizliği ve veri manifesti ile yeniden üretilebilirlik bu çalışmanın temel katkılarıdır.

### Sınırlamalar

- Üç deneysel kristal, tek protein ailesi, iki ligand kimyası. Genellenebilir büyük benchmark değil.
- Bağlanma cebi deneysel ligand centroid'inden verildi; kör bağlanma bölgesi keşfi değil.
- Reseptör monomer ve rijit kabul edildi, kristal suları/diğer HETATM'ler çıkarıldı. Holo protein zaten bağlanmaya uygun geometride olabilir. 3NS2 PYV occupancy 0,62 ve model alternativitesi nedeniyle referans kesinliği sınırlı.
- ABA iyonlaşma varsayımı fiziksel pH/serbest enerji hesabı değil; Vina skorları fiziksel bağlanma afinitesi değildir.
- Eşleştirilmiş sadece dört tohum, birer bağımsız biyolojik örnek değildir. Kesin binom aralıkları küçük örneklemde geniştir. Süreler ortak işlemcide seri ve paralel aşamalarla ölçüldü.
- Kristal geometrisinin doğru bulunması ligandın biyolojik agonist/antagonist etkisini kanıtlamaz. Islak laboratuvar doğrulaması, moleküler dinamik ve deneysel Kd ölçümü yoktur.
- Nohut dizisinden türler arası 3B poz, aktivite veya kuraklık direnci farkı çıkarılamaz.
- FBA için 9LED bir kovalent örnektir, standart non-kovalent yöntemin doğrudan uygulanması bilimsel olarak uygun değildir.

### Sonraki deney tasarımı

İlk adım: birden fazla ABA kristal yapısında moleküler hazırlığın ve protein konformasyonlarının etkisini daha geniş tohum setiyle sınamak, uygun yapı ve protonasyon kontrolü, pocket solvatasyonu ve gerekirse alternatif puanlama. Başarı ölçütleri deneyden önce korunur; skorları daha negatif yapmak değil, kristal referansı doğru geri kazanmak amaçlanır.

Nohut PYL2 için bir sonraki adım resmi model koordinatlarını elde etmek; *C. arietinum* ve *C. reticulatum* dizilerini doğru ortolog/izoform seçimiyle hizalamak, pLDDT/PAE ve cep güvenilirliği değerlendirmek. Kristal şablon üzerinde 3B hizalama ve docking yaptığımızda yalnızca şablondan taşınmış pozla kıyas yapacağız, bunu deneysel referans olarak adlandırmayacağız. ABA afinitesi/PP2C etkisi için biyokimyasal bağlanma ve enzim aktivite deneyi, kuraklık iddiası için kontrollü bitki su stresi deneyi gerekir. Çevik'in doğrudan FBA bulgusuna dönülecekse kovalent reaksiyon kimyasına uygun, ayrı bir hedef çalışması tasarlanır.

## 9. Kaynakça ve tekrar üretilebilir dosyalar

- Çevik S. ve ark. (2019). *Journal of Biosciences* 44:20. DOI [10.1007/s12038-018-9836-4](https://doi.org/10.1007/s12038-018-9836-4).
- Melcher K. ve ark. (2009). *Nature*, ABA reseptör kapı-kilit mekanizması. [3KB0 / DOI](https://doi.org/10.2210/pdb3KB0/pdb).
- Yin P. ve ark. (2009), ABA bağlı PYL2. [3KDI / DOI](https://doi.org/10.2210/pdb3KDI/pdb).
- Yuan X. ve ark. (2010). PYL1 ve PYL2'nin pyrabactin seçiciliği. [PMC makalesi](https://pmc.ncbi.nlm.nih.gov/articles/PMC2937922/) · [3NS2 DOI](https://doi.org/10.2210/pdb3NS2/pdb).
- Trott O., Olson A. J. (2010). AutoDock Vina. DOI [10.1002/jcc.21334](https://doi.org/10.1002/jcc.21334).
- Eberhardt J., Santos-Martins D., Tillack A. F., Forli S. (2021). AutoDock Vina 1.2.0. DOI [10.1021/acs.jcim.1c00203](https://doi.org/10.1021/acs.jcim.1c00203).
- [Vina resmi belgeleri](https://autodock-vina.readthedocs.io/) · [Meeko](https://github.com/forlilab/Meeko) · [RDKit](https://www.rdkit.org/) · [spyrmsd](https://github.com/RMeli/spyrmsd) · [R Project](https://www.r-project.org/).
- [9LED, Gao ve Zhou, PDB 2026 (makale yayınlanmamış PDB kaydı)](https://doi.org/10.2210/pdb9LED/pdb).
- [NCBI Gene LOC101510806](https://www.ncbi.nlm.nih.gov/gene/101510806) · [UniProt A0A1S2Y5M5](https://www.uniprot.org/uniprotkb/A0A1S2Y5M5/entry).

### Veri ve kod

[README ve çalıştırma komutları](README.md), [kaynak SHA-256](inputs/manifest.json), [protokol JSON](outputs/protocol.json), [ham koşu CSV](outputs/run_summary.csv), [bütün poz CSV](outputs/pose_metrics.csv), [R özetleri](r-results/), [ham koordinatlar ve hazırlanmış girdilerin arşivleri](archives/). Arşivdeki dosyalar sonradan yapılan görsel bir varsayım değil, hesaplamada kullanılan veya hesaplamadan doğrudan çıkan gerçek koordinatlardır.

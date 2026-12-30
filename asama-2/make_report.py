"""Build Turkish study report from independently checked run files."""
from pathlib import Path
import csv,json,statistics
P=Path(__file__).resolve().parent
def table(name):
 return list(csv.DictReader((P/name).open()))
runs=table('outputs/run_summary.csv'); poses=table('outputs/pose_metrics.csv'); sm=table('r-results/arm-summary.csv'); pair=table('r-results/charge-median.csv')
v=json.loads((P/'outputs/verification.json').read_text()); seq=json.loads((P/'outputs/chickpea-sequence/summary.json').read_text())
assert len(runs)==20==v['verified_runs'] and len(poses)==v['verified_poses'] and v['status']=='PASS'
def f(x,n=3):return f'{float(x):.{n}f}'.replace('.',',')
def armname(a):return a.replace('_A8S_q-1',' ABA(-)').replace('_A8S_q0',' ABA(0)').replace('_PYV_q0',' PYV(0)')
def pct(x):return f(float(x)*100,1)+'%'
def yes(x):return 'Evet' if float(x)<=2 else 'Hayır'
sections=[]
sections.append(f"""
## 6. Gerçek sonuçlar

20 deney çağrısı tamamlandı ve toplam **{len(poses)}** ham poz kaydedildi. Ayrı NetworkX denetim programı tüm {v['verified_runs']} koşuyu ve {v['verified_poses']} pozun kristal RMSD, Vina skor ve temaslarını ham PDBQT'den yeniden hesapladı; maksimum RMSD farkı {v['independent_max_abs_RMSD_diff_A']:.2e} Å, skor farkı {v['independent_max_abs_score_diff_kcal_mol']:.2e} kcal/mol, temas Jaccard farkı {v['independent_max_abs_contact_jaccard_diff']:.2e}. Eşik değerlendirmesi yuvarlanmamış değerlerle yapıldı. [Doğrulama JSON](outputs/verification.json).

### 6.1 Beş kolun önceden tanımlanmış birincil ve ikincil sonuçları

| Kol | İlk poz ≤2 Å | Dönen en az bir poz ≤2 Å | Medyan ilk RMSD (Å) | Medyan en iyi RMSD (Å) | İlk poz RMSD aralığı (Å) | Medyan skor (kcal/mol) | Medyan temas Jaccard |
|---|---:|---:|---:|---:|---:|---:|---:|
""")
for r in sm:
 sections.append(f"| {armname(r['arm'])} | {r['top1_success']}/{r['n']} | {r['any_success']}/{r['n']} | {f(r['median_top1_A'])} | {f(r['median_best_A'])} | {f(r['min_top1'])}–{f(r['max_top1'])} | {f(r['median_score'],2)} | {f(r['median_contact_jaccard'],3)} |\n")
sections.append("""
**Doğru okuma:** 2 Å eşiği bir yöntem doğrulama ölçütüdür; yüzdeye dönüştürülen tohum başarıları biyolojik bağlanma olasılığı değildir. Her poz ayrı biyolojik gözlem değildir. Bütün koşu ve poz tabloları açık, dolayısıyla en iyi örneği seçip kötü sonuçları saklamak mümkün değildir.

![İlk ve en iyi pose RMSD karşılaştırması](figures/rmsd.svg)

### 6.2 Tüm tohumlar: sonucu tek medyana gizlemeden inceleme

| Kol | Tohum | Poz sayısı | Skor (ilk) | İlk RMSD (Å) | En iyi RMSD (Å) | En iyi sıra | İlk poz ≤2 Å | Temas Jaccard | Süre (sn) |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
""")
for r in runs:
 sections.append(f"| {armname(r['arm'])} | {r['seed']} | {r['n_poses']} | {f(r['score_top1'],2)} | {f(r['rmsd_top1_A'])} | {f(r['rmsd_best_A'])} | {r['best_rank']} | {yes(r['rmsd_top1_A'])} | {f(r['jaccard_top1'],3)} | {f(r['seconds'],1)} |\n")
sections.append("""
### 6.3 Ligand hazırlığı ve eşleştirilmiş farklar

Fark = nötr ABA ölçütü − anyon ABA ölçütü. RMSD farkı negatifse nötr hazırlık daha yakın poz üretmiş, pozitifse daha uzak üretmiştir. Yük varsayımının etkisi kristal yapıya göre kıyaslanır; Vina skorunda doğrudan elektriksel kısmi yük terimi olmadığı ve başlangıç konformeri farklı üretilebildiği unutulmamalıdır.

| Yapı | Medyan RMSD farkı (Å) | Medyan skor farkı (kcal/mol) | Medyan temas Jaccard farkı |
|---|---:|---:|---:|
""")
for r in pair:sections.append(f"| {r['pdb']} | {f(r['rmsd_delta_neutral_minus_anion'])} | {f(r['score_delta_neutral_minus_anion'])} | {f(r['contact_delta_neutral_minus_anion'])} |\n")
ranking=[r for r in runs if float(r['rmsd_top1_A'])>2 and float(r['rmsd_best_A'])<=2];fail=[r for r in runs if float(r['rmsd_best_A'])>2];top=[r for r in runs if float(r['rmsd_top1_A'])<=2]
sections.append(f"""
Toplam **{len(top)}/20** koşuda skora göre ilk poz 2 Å ölçütünü geçti; **{len(ranking)}/20** koşuda yakın geometri arama çıktısında yer aldı ama ilk sıraya gelmedi; **{len(fail)}/20** koşuda döndürülen pozların hiçbiri eşiği geçmedi. Bu üç grup birbirini dışlar. Geometri ile skorun aynı olmadığını gösteren koşuları özellikle incelemek gerekir. [Eşleştirilmiş tohum tablosu](r-results/charge-paired.csv).
""")
if ranking:
 sections.append("\nYakın geometrinin ilk sıraya gelmediği örnekler:\n")
 for r in ranking:
  sections.append(f"- {armname(r['arm'])}, tohum {r['seed']}: ilk {f(r['rmsd_top1_A'])} Å, {r['best_rank']}. sıra {f(r['rmsd_best_A'])} Å.\n")
sections.append("""
![Her poz için Vina skoru ve kristal RMSD](figures/score-vs-rmsd.svg)

### 6.4 Bağlanma cebinin temasları ve somut yapılar

Kristal temasları ile ilk sıradaki hesaplamalı pozların örtüşmesi, RMSD'ye tamamlayıcı bir bilgi sağlar. Aynı cebin çok sayıda rezidüsüne yakın olmak doğru ligand yöneliminin garantisi değildir. [Her rezidünün tohumlara göre temas frekansı](r-results/contact-frequency.csv) incelenebilir.

![Kristal temas Jaccard değerleri](figures/contact-jaccard.svg)

Aşağıdaki görünüm önceden seçilen ilk tohum 11'i tüm beş kolda gösterir. Her yapı kendi kristal koordinat çerçevesinde; kristal ligandın ilk iki ana bileşen ekseninde 2B izdüşüm. Tahmin pozları ayrıca hizalanmadı. Çizgiler gerçek ligand ağır atom bağlantılarını temsil eder; bir protein kartunu veya moleküler dinamik simülasyonu değildir.

![Tohum 11 gerçek kristal ve Vina pozlarının izdüşümü](figures/seed11-real-poses.svg)

3B inceleme için [ham poz arşivleri](archives/) kullanılır: her koşuda PDBQT, her kolda kristal SDF, giriş ligand SDF/PDBQT, reseptör PDB/PDBQT ve atom haritası vardır. PDBQT'yi molekül görselleştirme aracında yüklerken Meeko atom eşleme kayıtlarını koruyun. H-bağ geometrisi ayrıca ölçülmeden H-bağı iddiası yapılmamalıdır.
""")
sections.append(f"""
## 7. Çalıştığımız nohut türüne veri temelli köprü

NCBI Gene [LOC101510806](https://www.ncbi.nlm.nih.gov/gene/101510806) nohut için PYL2 benzeri proteini anotasyon ile tanımlar; protein [XP_004498910.1](https://www.ncbi.nlm.nih.gov/protein/XP_004498910.1), UniProt [A0A1S2Y5M5](https://www.uniprot.org/uniprotkb/A0A1S2Y5M5/entry). Bu kayıt tahmin edilen genom anotasyonudur, Çevik'in proteomik ölçümünün parçası değildir. Gerçek UniProt FASTA dizisini indirdik (CC BY 4.0). Needleman–Wunsch hizalaması yaptık (eşleşme +2, farklı amino asit −1, boşluk −2).

- Gözlenen Arabidopsis kristal zinciri: {seq['template_length_observed']} amino asit; nohut proteini: {seq['target_length']} amino asit.
- {seq['aligned_pairs']} hizalı amino asit çifti, dizi kimliği {pct(seq['sequence_identity_aligned'])} (hizalı çiftler paydası; boşluklar dışarıda).
- Kristalde ABA'ya 4 Å içinde temas eden {seq['template_contacts']} rezidünün {seq['mapped_contact_positions']} konumu nohut dizisine eşleşti ve {seq['identical_contact_positions']} tanesi aynı amino asit ({pct(seq['contact_identity_aligned'])}).

| Arabidopsis kristal temas rezidüsü | Nohuttaki eşleşen konum | Nohut amino asidi | Aynı mı? |
|---|---:|---|---|
""")
for r in table('outputs/chickpea-sequence/alignment.csv'):
 if r['template_contact_4A']=='True': sections.append(f"| {r['template_residue']} | {r['chickpea_position']} | {r['chickpea_aa']} | {'Evet' if r['identical']=='True' else 'Hayır'} |\n")
sections.append("""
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
""")
summary_by_arm={r['arm']:r for r in sm}
a,b,c,d,e=(summary_by_arm[k] for k in ('3KB0_A8S_q-1','3KB0_A8S_q0','3KDI_A8S_q-1','3KDI_A8S_q0','3NS2_PYV_q0'))
abstract=f'''
## Özet · Ne yaptık, ne bulduk?

Kuraklık sinyaliyle ilişkili PYL2 reseptörünün üç gerçek X-ışını yapısında iki farklı ABA hazırlığı ve pyrabactin üzerinden 5 kol × 4 tohum = {len(runs)} AutoDock Vina koşusu çalıştırdık; {len(poses)} pozun tamamını bağımsız biçimde doğruladık. Eski 3KB0 anyon pilotunun yaklaşık {f(a['median_top1_A'])} Å medyan ilk RMSD ve {a['top1_success']}/4 başarı ile tekrarlandı. Fakat farklı bir ABA bağlı kristal yapı olan 3KDI'de nötr girişle {d['top1_success']}/4 ilk poz 2 Å sınırını geçti; medyan {f(d['median_top1_A'])} Å ve kristal temas Jaccard medyanı {f(d['median_contact_jaccard'])}. 3KB0 nötr girişte {b['any_success']}/4 koşuda yakın poz bulunduğu halde ilk sıra yalnızca {b['top1_success']}/4 oranında doğru geometriyi verdi (medyan en iyi {f(b['median_best_A'])} Å, ilk {f(b['median_top1_A'])} Å). 3KDI anyon ve 3NS2 PYV ilk pozları {c['top1_success']}/4 ve {e['top1_success']}/4 başarı gösterdi.

**Ana sonuç:** Daha gerçekçi poz üretmek sadece arama sayısını artırmakla çözülmüyor; reseptörün kristal konformasyonu, ligand hazırlığı ve sıralama arasındaki ilişki belirleyici. Bu veride nötr ABA varsayımı 3KDI için açıkça yararlı, 3KB0 içinse aramanın yakın poz bulmasını sağlarken sıralama sorununu ortadan kaldırmıyor. Nötr varsayımın fizyolojik olarak doğru olduğunu veya daha güçlü biyolojik bağlanma verdiğini iddia edemeyiz; score ve geometri farklıdır. Toplam {len(top)}/20 ilk poz eşiği geçti, {len(ranking)}/20 koşuda doğruya yakın bir poz bulunmuş olsa da ilk sıraya seçilmedi, {len(fail)}/20 koşu bütün dönen pozlarla başarısız oldu.

Nohut PYL2 gerçek referans dizisinde kristal ABA'nın 13 temas amino asidinin tamamını koruyan eşleşmeler görüldü. Bu, Sertan hocanın kuraklık çalışmasına hipotez düzeyinde bir köprü sağlar. Nohut 3B koordinatları edinilemediği için nohut üzerinde docking yapılmadı. Sonuçlarımız deneysel nohut afinitesi veya kuraklık dayanıklılığı kanıtı değildir.

'''
methods=(P/'report-methods.md').read_text()
methods=methods.replace('## 1. Araştırmanın biyolojik gerekçesi',abstract+'## 1. Araştırmanın biyolojik gerekçesi',1)
(P/'RAPOR.md').write_text(methods+'\n'+''.join(sections))
print('Report built',len((P/'RAPOR.md').read_text().split()),'words')

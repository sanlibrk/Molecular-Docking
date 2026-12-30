# Aşama 2 | Baştan sona doğrulanabilir moleküler docking

Önceki pilotun bıraktığı yerden devam: iki ABA bağlı PYL2 kristal yapısı, farklı ligand PYV kristal kontrolü ve ABA protonasyon durumuna duyarlılık. Reponun eski çalışması korunmuştur.

## Nasıl yeniden çalıştırılır?

Python 3.12, yerel R 4.5.0 ile test edildi; pip kurulumları ücretsiz açık kaynak paketleridir. İşlemler çalışma alanında, bir CPU çekirdeği kullanarak yapılır.

```bash
cd asama-2
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python unpack_inputs.py
python study.py
python verify.py
python sequence.py
python pose_plot_data.py
Rscript analyze.R
```

`study.py` deneysel PDBQT ve SDF dosyalarını çıkarır; `verify.py` ham PDBQT'leri farklı hesaplama yöntemiyle denetler; `sequence.py` nohut ve model bitki dizi ilişkisini hesaplar; `analyze.R` istatistik ve şekilleri oluşturur. Windows'ta PowerShell için aktivasyon `.venv\Scripts\Activate.ps1` biçimindedir. Meeko komut satırı programının PATH'te bulunması gerekir; gerekirse `MEEKO_RECEPTOR` ortam değişkenine tam program yolunu verin.

Kaynak koordinatlar sıkıştırılmış ve SHA-256 ile doğrulanmıştır. PDB/CCD için [wwPDB CC0 politikası](https://www.wwpdb.org/about/usage-policies), UniProt dizisi için [CC BY 4.0](https://www.uniprot.org/api-documentation/) geçerlidir. Veri sahipleri atıflarda belirtilmiştir. Nohut kristal yapısı edinilmemiştir; AlphaFold tahmin kaydı bulunmuş fakat koordinat dosyaları alınamamıştır. Bu nedenle nohut için gerçekleştirilen analiz **dizi hizalaması**, docking değil.

- [Akademik çalışma (tam rapor)](RAPOR.md)
- [Script ve yöntem parametreleri](study.py) · [Bağımsız doğrulama](verify.py) · [R analizi](analyze.R)
- [Tüm çalıştırmalar](outputs/run_summary.csv) · [Tüm poz ölçümleri](outputs/pose_metrics.csv) · [Bağımsız doğrulama](outputs/verification.json)
- [R özet tablosu](r-results/arm-summary.csv) · [Eşleştirilmiş protonasyon farkları](r-results/charge-paired.csv) · [Rezidü temas frekansı](r-results/contact-frequency.csv)
- [Nohut sekans kıyası](outputs/chickpea-sequence/summary.json) · [Dizi hizalama tablosu](outputs/chickpea-sequence/alignment.csv)

Ham poz/input arşivlerini `python unpack_inputs.py --outputs` ile açarak doğrudan inceleyebilirsiniz; bu işlem kayıtlı ölçümleri yeniden hesaplama değildir. Yeni çalıştırma için `study.py` ayrı adımdır. 

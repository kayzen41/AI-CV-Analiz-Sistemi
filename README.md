# AI CV Analiz Sistemi 📄🕵️‍♂️

Bu proje, PDF formatındaki CV dosyalarını analiz eden, adayın teknik/sosyal yeteneklerini çıkaran ve belirli iş rollerine göre eksik becerileri gösteren Streamlit tabanlı bir web uygulamasıdır.

Proje, başlangıç seviyesinde yapay zeka ve NLP yaklaşımını göstermek için kural tabanlı analiz mantığıyla hazırlanmış bir MVP çalışmasıdır. API anahtarı veya ücretli servis gerektirmez.

## 🚀 Özellikler

- **PDF CV Yükleme:** Kullanıcı PDF formatındaki CV dosyasını arayüzden yükler.
- **Metin Çıkarma:** PDF içindeki ham metin PyPDF2 ile okunur.
- **Yetenek Analizi:** Teknik ve sosyal yetenekler anahtar kelime/NLP yaklaşımıyla tespit edilir.
- **Güçlü Yönler:** Deneyim yılı, eğitim bilgisi ve kurum ifadeleri analiz edilir.
- **İş Rolü Eşleştirme:** Adayın becerileri Data Scientist, Frontend Developer, DevOps Engineer gibi rollerle karşılaştırılır.
- **Eksik Beceri Önerisi:** Her rol için eksik beceriler listelenir.
- **CV Puanı:** Basit bir puanlama mantığıyla CV profili 100 üzerinden değerlendirilir.

## 🛠️ Kullanılan Teknolojiler

- Python
- Streamlit
- PyPDF2
- SpaCy
- Regex

## 📁 Proje Yapısı

```text
AI-CV-Analiz-Sistemi/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── data/
    └── .gitkeep
```

## 📦 Kurulum

Önce projeyi bilgisayarına indir veya GitHub reposunu klonla:

```bash
git clone https://github.com/kayzen41/AI-CV-Analiz-Sistemi.git
cd AI-CV-Analiz-Sistemi
```

Sanal ortam oluştur:

```bash
python -m venv .venv
```

Windows PowerShell için:

```powershell
.\.venv\Scripts\Activate.ps1
```

Aktivasyon izni hatası alırsan:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Paketleri kur:

```bash
pip install -r requirements.txt
```

Uygulamayı çalıştır:

```bash
streamlit run app.py
```

Alternatif olarak Windows'ta şu komut daha sorunsuz çalışabilir:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Tarayıcıda genellikle şu adres açılır:

```text
http://localhost:8501
```

## 🧪 Kullanım

1. Uygulamayı başlat.
2. Sol menüden PDF formatındaki CV dosyanı yükle.
3. Sistem teknik yetenekleri, sosyal yetenekleri, güçlü yönleri ve uygun iş rollerini gösterir.
4. Eksik becerileri inceleyerek CV'ni geliştirebilirsin.

## ⚠️ Notlar

- Bu MVP sürümü en iyi İngilizce CV'lerde çalışır.
- Tarama görseli olan PDF'lerde metin çıkarılamayabilir.
- Analizler kural tabanlıdır; kesin işe alım kararı yerine eğitim/proje demosu amacıyla kullanılmalıdır.

## 📈 Gelecek Geliştirmeler

- [ ] Türkçe CV desteği
- [ ] OpenAI veya Hugging Face LLM entegrasyonu
- [ ] İş ilanı metni yükleyip CV ile karşılaştırma
- [ ] Daha gelişmiş puanlama sistemi
- [ ] PDF rapor çıktısı
- [ ] Vektör tabanlı semantik eşleştirme

## 👤 Geliştirici

- GitHub: [kayzen41](https://github.com/kayzen41)

## 📄 Lisans

Bu proje MIT lisansı ile yayınlanmıştır.

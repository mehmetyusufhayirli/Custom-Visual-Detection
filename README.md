# 👁️ Custom Visual Object Detection (Gerçek Zamanlı Nesne Tanıma Sistemi)

[![Turkish](https://img.shields.io/badge/Language-T%C3%BCrk%C3%A7e-red)](#t%C3%BCrk%C3%A7e)
[![English](https://img.shields.io/badge/Language-English-blue)](#english)

---

## Türkçe

Özel eğitilmiş bir **YOLO (You Only Look Once) derin öğrenme modeli (`best.pt`)** ve OpenCV kullanarak kamera görüntüsü üzerinden gerçek zamanlı nesne ve kişi tespiti yapan bilgisayarla görü (Computer Vision) projesidir. Sistem, algılanan her bir nesne sınıfını (şişe, cep telefonu vb.) özel BGR renk eşlemeleriyle çerçeveleyerek anlık olarak ekranda gösterir.

### 📂 Proje Dosya Yapısı

* **`debugger.py`**: Kamerayı başlatan, eğitilmiş YOLO modelini yükleyen ve tespit edilen sınıfları özel renk kodlarıyla gerçek zamanlı görselleştiren ana Python betiği.
* **`best.pt`**: Özel veri seti ile eğitilmiş YOLO nesne tanıma model ağırlıkları.
* **`requirements.txt`**: Projenin çalışması için gerekli Python kütüphaneleri.

### ⚙️ Kurulum ve Çalıştırma

1. **Depoyu bilgisayarınıza klonlayın:**
   ```bash
   git clone [https://github.com/mehmetyusufhayirli/Custom-Visual-Detection.git](https://github.com/mehmetyusufhayirli/Custom-Visual-Detection.git)
   cd Custom-Visual-Detection
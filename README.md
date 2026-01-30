# APLIKASI HELMET DETECTION MENGGUNAKAN YOLOv8

## 📌 Deskripsi Proyek

Aplikasi ini merupakan proyek **Computer Vision** untuk mendeteksi penggunaan **helm (Helmet / No Helmet)** menggunakan metode **YOLOv8 (You Only Look Once)**. Sistem ini dapat digunakan sebagai simulasi pemantauan keselamatan pengendara, misalnya pada area kampus, jalan raya, atau kawasan industri.

Aplikasi dibangun menggunakan **Python**, **Ultralytics YOLOv8**, dan **OpenCV**.

---

## 🎯 Tujuan

* Mengimplementasikan algoritma object detection YOLOv8
* Mendeteksi objek helm secara real-time / dari media
* Memahami workflow Computer Vision modern

---

## 🧠 Teknologi yang Digunakan

* Python 3.10
* Ultralytics YOLOv8
* PyTorch
* OpenCV

---

## 📂 Struktur Folder

```
APLIKASI-HELMET-DETECTION-YOLO/
│
├─ app.py                 # File utama aplikasi
├─ README.md              # Dokumentasi proyek
├─ requirements.txt       # Daftar dependency
├─ models/                # Model YOLO
│   ├─ best.pt            # Model hasil training
│   └─ yolov8n.pt         # Model YOLOv8 default
├─ assets/                # Asset pendukung
│   └─ hero_image.png
└─ .gitignore
```

---

## ▶️ Cara Menjalankan Aplikasi

### 1️⃣ Clone Repository

```bash
git clone https://github.com/dvibnu/APLIKASI-HELMET-DETECTION-YOLO.git
cd APLIKASI-HELMET-DETECTION-YOLO
```

### 2️⃣ Install Dependency

Disarankan menggunakan virtual environment.

```bash
pip install -r requirements.txt
```

### 3️⃣ Jalankan Aplikasi

```bash
python app.py
```

---

## 📊 Output

Aplikasi akan menampilkan hasil deteksi:

* Helmet
* No Helmet

Dalam bentuk bounding box dan confidence score.

---

## 📝 Catatan

* Model `.pt` disimpan pada folder `models/`
* Aplikasi ini dibuat untuk **keperluan pembelajaran dan tugas perkuliahan**

---

## 👤 Author

**Devi Ibnu Nabila** – Computer Vision Project

# Kamera dengan Animasi Love

Program Python sederhana untuk menampilkan kamera secara mirror, mendeteksi wajah, dan menambahkan animasi love pixel di atas kepala.

## Fitur

- Membuka kamera utama (indeks `0`).
- Membalik gambar secara horizontal seperti cermin.
- Mendeteksi wajah menggunakan Haar Cascade yang disertakan dengan OpenCV.
- Menampilkan deretan love pixel berwarna pink di atas wajah.
- Menganimasikan love dengan efek denyut, gerakan naik, dan fade.
- Membuka pratinjau dalam jendela yang bisa diubah ukurannya, dengan ukuran awal 960 × 720 piksel.
- Memproses gambar langsung dari kamera; program tidak menyimpan rekaman atau gambar.

## Persiapan

Pastikan Python dan `pip` tersedia. Pasang dependensi berikut di terminal:

```powershell
python -m pip install opencv-python==4.12.0.88 numpy
```

OpenCV 4.12 diperlukan karena program memakai `cv2.CascadeClassifier` untuk deteksi wajah.

## Menjalankan

Buka terminal di folder proyek, lalu jalankan:

```powershell
python camera.py
```

Izinkan akses kamera jika Windows meminta izin. Tekan **Q** atau **Esc** pada jendela kamera untuk keluar.

## Pemecahan masalah

- **Kamera tidak dapat dibuka:** pastikan kamera tersambung, tidak sedang dipakai aplikasi lain, dan izin kamera untuk aplikasi desktop aktif.
- **Gagal membaca gambar:** tutup aplikasi lain yang menggunakan kamera lalu jalankan kembali program.
- **`cv2` tidak memiliki `CascadeClassifier`:** pastikan versi OpenCV adalah `4.12.0.88` dengan menjalankan `python -m pip show opencv-python`.
- **Tidak ada love yang muncul:** pastikan wajah terlihat jelas dan cukup terang di dalam frame kamera.

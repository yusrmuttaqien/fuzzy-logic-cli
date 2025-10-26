# Logika Fuzzy untuk Pengadaan Produk dan Layanan

Implementasi Logika Fuzzy untuk mengevaluasi dan memilih pemasok dalam pengadaan produk dan layanan. Sistem ini membantu organisasi membuat keputusan dengan mempertimbangkan berbagai kriteria sekaligus, menangani ketidakpastian dan ketidaktepatan dalam evaluasi pengadaan menggunakan prinsip-prinsip logika fuzzy.

Logika fuzzy memodelkan hubungan kompleks dalam pengambilan keputusan pengadaan, menangani kriteria evaluasi yang ambigu, dan membuat sistem yang meniru penalaran manusia untuk pemilihan pemasok.

- - - -

## Logika
Komponen-komponen utama:

### Fungsi Keanggotaan :
Fungsi keanggotaan mendefinisikan tingkat keanggotaan suatu nilai dalam himpunan fuzzy. Fungsi-fungsi ini menerjemahkan variabel menjadi kedalam fuzzy.

### Sistem Inferensi : 
Inferensi menafsirkan aturan-aturan pengadaan fuzzy untuk menghasilkan rekomendasi. Dalam mengevaluasi kualitas, biaya, waktu pengiriman, atau keandalan, inferensi memproses input-input fuzzy ini dan menghasilkan rekomendasi output untuk pemilihan pemasok.

### Defuzzifikasi : 
Defuzzifikasi menjembatani antara evaluasi fuzzy dan keputusan pengadaan. Dengan mengonversi output fuzzy menjadi rekomendasi yang jelas, defuzzifikasi memungkinkan pengambilan keputusan yang dapat dilakukan dalam proses pemilihan pemasok.

### Sistem Berbasis Aturan : 
Di inti dari evaluasi pengadaan adalah sistem berbasis aturan. Sistem-sistem ini menggambarkan hubungan antara atribut pemasok dan tingkat rekomendasi menggunakan aturan linguistik. Sistem mengevaluasi kombinasi seperti: "Jika kualitas sangat baik DAN biaya tinggi DAN keandalan tinggi, maka rekomendasikan pada tingkat tinggi" atau "Jika kualitas buruk ATAU keandalan rendah, maka rekomendasikan pada tingkat rendah."

## Fitur
* __Fungsi Keanggotaan__ : Implementasi berbagai fungsi keanggotaan untuk menangkap variabel untuk penilaian kualitas, biaya, waktu pengiriman, dan keandalan.
* __Mesin Inferensi Pengadaan__ : Implementasi aturan inferensi yang mempertimbangkan semua kriteria pengadaan untuk evaluasi pemasok.
* __Sistem Rekomendasi Pemasok__ : Menghasilkan tingkat rekomendasi yang jelas (Rendah, Sedang, Tinggi) berdasarkan evaluasi fuzzy terhadap atribut pemasok.
* __Sistem Berbasis Aturan__ : Mendefinisikan dan memanipulasi aturan-aturan pengadaan fuzzy untuk memodelkan hubungan rumit antara kinerja pemasok dan tingkat rekomendasi.

## Kriteria yang Dievaluasi
* __Kualitas__ : Skor kualitas produk atau layanan pemasok (0-100)
* __Biaya__ : Efektivitas biaya dan nilai yang disediakan oleh pemasok (0-100, semakin tinggi semakin baik nilainya)
* __Waktu Pengiriman__ : Ketepatan waktu dan keandalan pengiriman (0-100, semakin tinggi semakin tepat waktu)
* __Keandalan__ : Keandalan dan kepercayaan keseluruhan dari pemasok (0-100)

## Prasyarat
* Python 3.x
* Untuk menggunakan fitur visualisasi: `pip install matplotlib`

## Menjalankan
* Clone repositori di Perangkat Lokal.
* Instal matplotlib untuk visualisasi: `pip install matplotlib`
* Jalankan perintah berikut: `python FuzzyLogic.py`
* Program akan mengevaluasi pemasok sampel dan menampilkan tingkat rekomendasi mereka
* Opsional: Gunakan `python FuzzyLogic.py --visualize` untuk melihat grafik fungsi keanggotaan saja
* Opsional: Gunakan `python FuzzyLogic.py --test` untuk menjalankan uji evaluasi pemasok saja

## Fitur Visualisasi
Implementasi ini menyertakan kemampuan visualisasi logika fuzzy:
* Grafik fungsi keanggotaan untuk setiap variabel input (Kualitas, Biaya, Waktu Pengiriman, Keandalan)
* Grafik fungsi keanggotaan output untuk tingkat rekomendasi
* Plot interaktif yang menunjukkan bagaimana nilai input dipetakan ke nilai keanggotaan

## Kredit
Implementasi ini merupakan pengembangan dari kode sumber asli yang tersedia di: https://github.com/Shubhm1shra/Fuzzy-Logic.git

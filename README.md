**📱 Sistem Rekomendasi Smartphone**

Deskripsi proyek:
Sistem Rekomendasi Smartphone adalah aplikasi berbasis Streamlit yang membantu pengguna menemukan smartphone berdasarkan merk dan budget yang diinginkan.
Selain memberikan rekomendasi, aplikasi ini juga digunakan untuk menganalisis dan membandingkan performa tiga algoritma sorting, yaitu Bubble Sort, Selection Sort, dan Insertion Sort.

Tujuan proyek:
1. Mengimplementasikan algoritma sorting secara manual tanpa menggunakan fungsi bawaan Python.
2. Membandingkan performa Bubble Sort, Selection Sort, dan Insertion Sort.
3. Menampilkan hasil pengurutan smartphone berdasarkan harga.
4. Memberikan visualisasi perbandingan waktu eksekusi dan jumlah comparison.

Fitur utama:
- Upload dataset smartphone (.csv)
- Filter smartphone berdasarkan merk
- Filter smartphone berdasarkan budget maksimum
- Pengurutan harga secara Ascending atau Descending
- Pemilihan algoritma sorting
- Perbandingan performa algoritma
- Visualisasi grafik hasil pengujian
- Analisis kompleksitas algoritma

Algoritma yang digunakan:
1. Bubble sort : membandingkan elemen yang berdekatan dan menukarnya jika urutannya salah.
   Kompleksitas:
   Best Case: O(n), Average Case: O(n²) , Worst Case: O(n²)
2. Selection sort : mencari elemen terkecil atau terbesar lalu menempatkannya pada posisi yang sesuai.
   Kompleksitas:
   Best Case: O(n²), Average Case: O(n²), Worst Case: O(n²)
3. Insertiton sort : menyisipkan elemen ke posisi yang tepat pada bagian data yang sudah terurut.
   Kompleksitas:
   Best Case: O(n), Average Case: O(n²), Worst Case: O(n²)

Cara Menjalankan Program
1. Install dependency
pip install -r requirements.txt
2. Jalankan aplikasi
streamlit run app.py
3. Upload dataset smartphone dalam format CSV.
4. Masukkan merk smartphone.
5. Masukkan budget maksimum.
6. Pilih algoritma sorting.
7. Klik tombol "Cari Rekomendasi"

Hasil yang ditampilkan:
1. Daftar smartphone yang sesuai kriteria
2. Waktu eksekusi masing-masing algoritma
3. Jumlah comparison masing-masing algoritma
4. Grafik perbandingan algoritma
5. Kesimpulan algoritma tercepat dan paling efisien

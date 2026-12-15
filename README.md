# Laporan Tugas Praktikum: Largest Monotonically Increasing Subsequence & The Knight's Tour

Bahasa: Python 3 | File: `lis_tree.py`, `knights_tour.py`

## Bagian 1. Largest Monotonically Increasing Subsequence (LIS)

### 1.1 Deskripsi Masalah

Diberi deret bilangan, cari subsequence terpanjang yang nilainya naik (urutan posisi tetap, elemen boleh loncat). Contoh dari slide: `4, 1, 13, 7, 0, 2, 8, 11, 3`.

### 1.2 Konsep Tree yang Dipakai

Deret diubah jadi tree:

- **Root** (kosong) punya anak berupa semua elemen deret.
- Anak dari sebuah node `x` adalah elemen yang **posisinya setelah x** dan **nilainya lebih besar dari x**.
- Satu path dari root ke daun = satu increasing subsequence. Jadi LIS = path terpanjang dari root ke daun (tidak termasuk root).

Berdasarkan Teorema 2-1, setiap pasangan vertex di tree terhubung oleh path yang unik, jadi tiap subsequence terwakili tepat satu path. Berdasarkan Teorema 2-2, jumlah edge = jumlah vertex - 1 (bisa dipakai buat ngecek tree yang dibangun sudah benar).

### 1.3 Algoritma

1. Buat node root (indeks -1) dengan anak semua indeks `0..n-1`.
2. Untuk tiap indeks `i`, anaknya = semua `j > i` dengan `seq[j] > seq[i]`.
3. Telusuri tree dengan DFS dari root sambil mencatat path.
4. Setiap sampai di daun, bandingkan panjang path dengan panjang terbaik. Kalau lebih panjang, ganti. Kalau sama, simpan juga (supaya semua solusi muncul).
5. Tampilkan panjang LIS dan seluruh solusinya.

Kompleksitas: membangun tree O(n²). DFS bisa eksponensial pada kasus terburuk karena menyusuri semua path. Ini wajar untuk pendekatan tree, karena tujuannya menunjukkan semua solusi.

### 1.4 Fitur Tambahan

- Input deret bebas (pisah spasi atau koma), bisa diulang berkali-kali tanpa restart.
- Validasi input (selain bilangan bulat ditolak).
- Opsi menampilkan tree dalam bentuk teks.
- Menampilkan **semua** solusi LIS, bukan cuma satu.

### 1.5 Hasil Uji

Input: `4,1,13,7,0,2,8,11,3`

```
Panjang LIS = 4  (jumlah solusi: 4)
   4 -> 7 -> 8 -> 11
   1 -> 7 -> 8 -> 11
   1 -> 2 -> 8 -> 11
   0 -> 2 -> 8 -> 11
```

Hasilnya cocok dengan tree di slide: path terpanjang berisi 4 node.

### 1.6 Kesimpulan

LIS dari deret contoh adalah 4 dengan 4 kemungkinan subsequence. Pendekatan tree benar secara output dan mudah dijelaskan secara visual.

## Bagian 2. The Knight's Tour

### 2.1 Deskripsi Masalah

Kuda diletakkan di sebuah kotak papan catur 8 x 8, lalu bergerak dengan langkah kuda sampai mengunjungi semua kotak tepat satu kali.

- **Open tour**: boleh berakhir di kotak mana saja.
- **Closed tour**: kotak terakhir harus menyerang (satu langkah kuda dari) kotak awal, jadi rute membentuk siklus.

### 2.2 Konsep Graf

Papan dimodelkan sebagai graf: tiap kotak adalah vertex, dan dua kotak dihubungkan edge kalau jaraknya satu langkah kuda. Open tour = **Hamiltonian path**, closed tour = **Hamiltonian cycle** pada graf ini.

Catatan: closed tour hanya ada kalau N genap dan N >= 6. Graf kuda itu bipartit (warna kotak bergantian tiap langkah), jadi siklus butuh jumlah kotak genap. Tour penuh juga tidak ada untuk N = 2, 3, 4.

### 2.3 Algoritma (Backtracking + Heuristik Warnsdorff)

1. Taruh kuda di kotak awal, beri nomor 1.
2. Dari posisi sekarang, ambil semua kotak tujuan yang belum dikunjungi.
3. Urutkan berdasarkan jumlah langkah lanjutan dari kotak itu (paling sedikit didahulukan). Jika nilainya sama, ikuti urutan `MOVES`.
4. Pindah ke kandidat pertama, lalu ulangi secara rekursif.
5. Jika buntu, mundur satu langkah (backtrack) dan coba kandidat berikutnya.
6. Selesai jika 64 kotak terisi.
7. Untuk closed tour, tour hanya diterima kalau kotak ke-64 menyerang kotak ke-1. Kalau tidak, ulangi lagi.

Alasan heuristiknya: kotak yang sulit dijangkau (sedikit tetangga) dikunjungi lebih dulu supaya tidak terisolasi di akhir.

### 2.4 Fitur Tambahan

- Ukuran papan N dan kotak awal bisa dipilih pengguna.
- Pilihan mode open atau closed.
- Validasi (closed untuk N ganjil atau N < 6, tour untuk N = 2 sampai 4).
- Keluaran berupa papan bernomor, notasi catur rute, dan **gambar rute** (`rute_knights_tour.png`, titik hijau = awal, merah = akhir, garis penutup untuk closed).

### 2.5 Hasil Uji

**Open tour** (mulai a8, pojok kiri atas):

```
 1 14 29 52 11 16 19 48
30 53 12 15 28 49 10 17
13  2 55 36 51 18 47 20
54 31 60 39 56 27 50  9
 3 40 35 64 37 46 21 26
32 61 38 59 24 57  8 45
41  4 63 34 43  6 25 22
62 33 42  5 58 23 44  7
```

**Closed tour** (mulai a8):

```
 1 16 57 34  3 18 21 44
56 33  2 17 58 43  4 19
15 64 53 60 35 20 45 22
32 55 36 63 52 59 42  5
37 14 61 54 41 46 23 50
28 31 40 47 62 51  6  9
13 38 29 26 11  8 49 24
30 27 12 39 48 25 10  7
```
Pada closed tour, kotak 64 (posisi b6) menyerang kotak 1 (a8): selisih 1 kolom dan 2 baris, jadi valid sebagai langkah kuda. Setiap angka 1 sampai 64 muncul tepat sekali, dan setiap angka berurutan berjarak satu langkah kuda.

### 2.6 Kesimpulan

Heuristik Warnsdorff dengan retry acak menemukan open dan closed tour 8 x 8 dengan cepat. Rute divisualisasikan otomatis oleh program sehingga tidak perlu digambar manual.

## Lampiran: Cara Menjalankan

```
python3 lis_tree.py
python3 knights_tour.py      # gambar butuh: pip install matplotlib
```

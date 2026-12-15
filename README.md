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

Posisi kotak ditulis sebagai (baris, kolom), dihitung dari pojok kiri atas.

### 2.2 Konsep Graf

Papan dimodelkan sebagai graf: tiap kotak adalah vertex, dan dua kotak dihubungkan edge kalau jaraknya satu langkah kuda. Open tour = **Hamiltonian path**, closed tour = **Hamiltonian cycle** pada graf ini.

Catatan: closed tour hanya ada kalau N genap dan N >= 6. Graf kuda itu bipartit (warna kotak bergantian tiap langkah), jadi siklus butuh jumlah kotak genap. Tour penuh juga tidak ada untuk N = 2, 3, 4.

### 2.3 Algoritma (Backtracking + Heuristik Warnsdorff)

1. Taruh kuda di kotak awal, beri nomor 1.
2. Dari posisi sekarang, ambil semua kotak tujuan yang belum dikunjungi.
3. Urutkan berdasarkan jumlah langkah lanjutan dari kotak itu (paling sedikit didahulukan). Jika nilainya sama, ikuti urutan `MOVES`.
4. Pindah ke kandidat pertama, lalu ulangi secara rekursif.
5. Jika buntu, mundur satu langkah (backtrack) dan coba kandidat berikutnya.
6. Selesai jika semua kotak terisi.
7. Untuk closed tour, pencarian dimulai dari (1,1) dan kotak terakhir harus menyerang (1,1). Cabang dipangkas jika semua kotak penyerang (1,1) sudah terpakai. Siklus yang didapat lalu digeser agar kotak pilihan pengguna menjadi langkah 1.

Alasan heuristiknya: kotak yang sulit dijangkau (sedikit tetangga) dikunjungi lebih dulu supaya tidak terisolasi di akhir. Program tidak memakai bilangan acak, sehingga masukan yang sama selalu menghasilkan rute yang sama.

### 2.4 Fitur Tambahan

- Ukuran papan bisa dipilih dari 5 sampai 10.
- Kotak awal bisa dipilih pengguna.
- Validasi masukan: angka di luar rentang diminta ulang, dan kasus yang tidak punya solusi ditolak sebelum pencarian.
- Keluaran berupa papan bernomor, daftar rute (baris, kolom), dan gambar rute (`rute_knights_tour.png`, titik = awal, panah = akhir).

### 2.5 Hasil Uji

**Open tour** (mulai (1,1), berakhir di (5,4)):

```
 1 26 15 24 29 42 13 32
16 23 28 43 14 31 56 41
27  2 25 30 63 54 33 12
22 17 52 59 44 57 40 55
 3 48 21 64 53 62 11 34
18 51 60 45 58 37  8 39
47  4 49 20 61  6 35 10
50 19 46  5 36  9 38  7
```

**Closed tour** (mulai (1,1)):

```
 1 26 15 24 43 48 13 40
16 23 64 49 14 41 44 47
27  2 25 42 63 46 39 12
22 17 52 55 50 37 60 45
 3 28 21 62 53 56 11 38
18 31 54 51 36 61  8 59
29  4 33 20 57  6 35 10
32 19 30  5 34  9 58  7
```

Pada closed tour, kotak ke-64 di (2,3) menyerang kotak ke-1 di (1,1): selisih 1 baris dan 2 kolom, sehingga rutenya membentuk siklus.

### 2.6 Kesimpulan

Backtracking dengan heuristik Warnsdorff menemukan open dan closed tour 8 x 8 dengan cepat. Rute divisualisasikan otomatis oleh program sehingga tidak perlu digambar manual.

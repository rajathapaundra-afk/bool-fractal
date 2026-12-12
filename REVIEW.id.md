# Phase 9 | Catatan untuk penelaah

13 Desember 2026. Draf untuk pemeriksaan internal. Belum diajukan, ditinjau pihak luar, atau dinilai prioritasnya oleh ahli. Naskah sengaja tanpa nama penulis. Kontribusi ChatGPT dan Codex dari OpenAI dijelaskan pada halaman pertama serta di [catatan penggunaan AI](AI_DISCLOSURE.md).

## Klaim dan batasannya

Sumber BFk.tex dan PDF hasil kompilasinya memuat bukti mandiri untuk pilihan geometri fase 6 pada parameter lama, memakai hasil Hochman sebagai teorema eksternal. Yang dicari adalah realisasi pengodean digit di dalam tabel tujuan XOR yang telah ditetapkan. Bit 3 menambahkan akses ke komponen yang sudah disiapkan. Gerbang awal berubah bersama target. Keluarga transformasi diperluas ketika k naik. Tidak ada klaim mengatur spektrum kontinu dengan 1 bit pada satu graf tetap.

Batas hitungan tambahan pada halaman 2 memberi paling banyak 9n+66 bit aktif. Untuk galat epsilon dapat dipilih n sebesar maksimum 3 dan pembulatan atas log basis dua dari 5/epsilon. Jumlah bit aktif tumbuh paling cepat linear dalam log(1/epsilon). Panjang tabel penuh adalah 4^k. Dengan k minimum dari teorema, panjang tabel penuh tumbuh paling cepat kuadratik dalam log(1/epsilon). Menyimpan satu indeks aktif juga memerlukan 2k bit. Tidak ada klaim optimalitas.

## Penelusuran pembanding

Pencarian web terarah atas artikel, preprint dan metadata, mencakup istilah graph-directed Hausdorff dimension, extended dimension spectrum, beta-shift, finite type, regular languages, single edge dan dimension approximation. Cakupan terbatas. Tidak ada tinjauan sistematis MathSciNet atau zbMATH maupun jaminan semua hasil relevan sudah ditemukan.

| Rujukan dan tingkat pemeriksaan | Hubungan terhadap klaim |
|---|---|
| [Ghenciu dan Pavlov](https://arxiv.org/pdf/2308.15189), definisi dan abstrak, [edisi jurnal](https://doi.org/10.1016/j.jmaa.2025.130267) | Pembanding terdekat. Mereka memperoleh interval penuh via subsistem shift tertutup dan memakai beta-shift. Periksa syarat open set di definisi konstruksi konformal. Di sini setiap mask berhingga dan penutupan himpunan nilai saat k bertambah mengisi interval. |
| [Chousionis, Leykekhman dan Urbański](https://arxiv.org/abs/1802.01125), abstrak | Spektrum subsistem pada sistem Markov terarah konformal telah dipelajari. |
| [Mauldin dan Williams](https://doi.org/10.1090/S0002-9947-1988-0961615-4), abstrak | Kerangka graf berbobot dan dimensi sudah klasik. Jangan mengasumsikan hasil pemisahan langsung berlaku pada BF. |
| [Parry](https://doi.org/10.1007/BF02020954), metadata dan rujukan sekunder | Ekspansi beta adalah metode lama. Identitas digit di naskah dibuktikan langsung. |
| [Farkas](https://arxiv.org/abs/1505.05746), metadata dan abstrak | Aproksimasi melalui IFS serupa-diri sudah punya preseden. Periksa perbedaan antara memulihkan dimensi atraktor dan membuktikan kesamaan dengan skor tekanan. |
| [Hochman](https://arxiv.org/pdf/1503.09043#page=8), Korolari 1.7 | Satu-satunya teorema khusus tentang overlap yang dipakai. Terapkan pada IFS berhingga kata kembali pertama ke state 2. Audit ulang syarat aljabar, irreducibility dan ketiadaan exact overlap di halaman 4. |
| [Block Gorman dan Schulz](https://arxiv.org/abs/2205.02915), [Bárány, Käenmäki dan Nissinen](https://arxiv.org/abs/2307.16263), abstrak | Hubungan automata dengan dimensi serta sistem graf inhomogen sudah dipelajari. |

## Pertanyaan untuk audit eksternal

1. Apakah pengodean XOR ini hanya perubahan indeks dari konstruksi renewal yang sudah terbit? Cari pembanding dengan biaya state dan batas galat yang sebanding.
2. Apakah pemotongan sistem kembali pertama ke [1] memenuhi semua prasyarat Korolari 1.7? Bedakan [1] yang berarti state 2 dari himpunan U yang terdiri atas delapan salinan.
3. Periksa pembagian koefisien radikal sebelum reduksi modulo 5 dan langkah memindahkan peta terakhir ke depan di bukti titik tetap.
4. Periksa apakah digit dengan akhiran nol, n=3, dan target di tepi interval mempertahankan saksi rotasi.
5. Dapatkah rumus batas biaya diperketat dengan metode automata yang sudah dikenal? Ketiadaan pembanding identik dalam pencarian ini tidak membuktikan kebaruan.

## Reproduksi

Gunakan Python 3.10+ tanpa dependensi tambahan. Jalankan di direktori repositori.

    python -B example.py
    python -B test_density.py
    python -B verify_density.py
    python -B matrix_audit.py
    python -B density.py 2.5 --ambient 3 --epsilon 1e-9 --out new.json
    python -B verify_density.py new.json
    tectonic BFk.tex

Perintah terakhir opsional untuk membangun ulang PDF. Tectonic dapat mengunduh komponen TeX saat pertama kali dijalankan. Berkas JSON menyimpan pecahan sebagai teks. gates8.json berisi 10 kasus, fine8.json satu kasus presisi tinggi. Pada contoh kecil halaman 2, baca tiga digit pertama dari basis (10/7)^5. Contoh kecil memakai n=3. Contoh target 2,5 pada tabel akhir memakai n=33.

matrix_audit.py berdiri sendiri dan tidak mengimpor generator. Ia membaca bit, menguji akses, dua saksi rotasi, dan semua pivot yang diperlukan pada blok graf terjangkau dengan pecahan serta batas akar kuadrat integer. Ini pemeriksaan implementasi kedua dalam proyek yang sama. Ia tidak membuktikan sendiri geometri, konsistensi untuk seluruh k, atau prioritas. Ringkasan dijalankan ulang saat paket diekstrak. Logika program fase 8 dipertahankan.

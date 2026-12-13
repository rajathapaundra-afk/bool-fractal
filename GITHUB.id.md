# Panduan publikasi GitHub

Repo ini berisi naskah dan kode penelitian BFₖ. Folder induk, aplikasi Fractal Studio, aset, dan arsip lama berada di luar cakupan rilis.

## Identitas yang disarankan

- Nama repositori — bool-fractal
- Deskripsi — Finite Boolean graphs for approximating Hausdorff dimension. Includes an AI-assisted research draft, a Python generator and reproducible numerical checks.
- Topik — fractals, hausdorff-dimension, graph-theory, iterated-function-systems, reproducible-research, python, latex
- Cabang utama — main
- Status — Draf penelitian, belum melewati tinjauan sejawat eksternal.

## Sebelum publikasi

1. Tinjau atribusi akun, nama penulis dan kebijakan AI tujuan publikasi. [Catatan AI](AI_DISCLOSURE.md) menjelaskan bantuan AI dan batas pemeriksaan.
2. Periksa [MIT](LICENSE) untuk perangkat lunak dan [CC BY 4.0](LICENSES/CC-BY-4.0.txt) untuk naskah, dokumentasi dan data. Pertahankan kedua berkas lisensi.
3. Pastikan daftar berkas dan riwayat commit sesuai dengan yang ingin dibagikan. Jalankan pemeriksaan berikut dari folder repositori.

```sh
git status --short --branch
git ls-files
git log --oneline --stat
git remote -v
python -B example.py
python -B test_density.py
python -B verify_density.py
python -B matrix_audit.py
```

4. Kalau memakai GitHub Desktop, gunakan **Add an Existing Repository** pada folder yang memiliki subfolder .git. Periksa akun dan visibilitas sebelum memilih **Publish repository**. Publikasi hanya dilakukan setelah pemilik memutuskan untuk mengunggahnya.
5. Setelah publikasi, periksa tab Actions, tautan README dan tombol sitasi. Tambahkan URL final ke metadata sitasi. Periksa hasil CI pada semua versi Python yang tercantum sebelum melaporkan status tes GitHub.

## Arsip lokal

ZIP sumber berisi isi commit beserta folder tersembunyi .github. Bundle Git juga menyimpan riwayat. Jika hanya memiliki bundle, jalankan dari folder yang memuatnya dengan tujuan baru yang belum ada.

```sh
git clone -b main bool-fractal.bundle bool-fractal
```

Salinan dari bundle memiliki origin lokal yang menunjuk ke berkas bundle. Periksa tujuan remote sebelum menghubungkan salinan itu ke GitHub.

Untuk berbagi naskah sebagai PDF kelak, kompilasi BFk.tex dari commit yang akan dirilis dan cek pengungkapan AI di halaman pertama. PDF lama dan arsip eksperimen tidak dimasukkan ke Git.

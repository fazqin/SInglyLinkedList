# Laporan Program Singly Linked List

**Nama:** Faza Qinthoro
**NIM:** 25110500023

## Judul Tema Program
To-Do List Manager pake Json(Singly Linked List)

## Penjelasan Singkat Program
Jadi program yang saya bikin itu adalah pengeloloa daftar tugas sederhan yang berbasis CLI dengan inisiatif tambahan menggunakan JSON sebagai wadah untuk menampung data yang masuk agar user gak harus isi ulang, dan juga implementasi struktur data singly linked list yang dibangun daari 2 class yaitu class Node dan class SinglyLinkedList. 

```
==================================================
 TO DO LIST MANAGER (Singly Linked List)
==================================================
1. Tambah Task di AWAL
2. Tambah Task di AKHIR
3. Hapus Task berdasarkan ID
4. Cari Task berdasarkan ID
5. Tampilkan Task Belum Selesai
6. Tampilkan SEMUA Task
7. Tandai Task sebagai DONE
8. Jumlah Task
0. KELUAR
--------------------------------------------------
Pilih menu (0-8): 6

 === SEMUA TASK ===
ID | Title                    | Status
------------------------------------------
 3 | skincare                 | pending
 2 | bersih bersih            | pending
 1 | tugas DS                 | doing
 4 | cukur rambut             | pending
------------------------------------------
  Total task: 4
```

## Analisis Big-O

1. **Menambahkan data di awal (`add_first`)**
   - **O(1)**
   - **penjelasan** Penambahan node paling pertama cuma perlu mengarahkan node baru menuju elemen `head` saat ini, dan kemudian mengganti pointer `head` agar mengarah ke node yang baru dimasukkan. Operasi ini berjalan konstan dan gak terpengaruh oleh jumlah data/node yang udah ada.

2. **Menambahkan data di akhir (`add_last`)**
   - **O(N)** 
   - **penjelasan** Karena kode program struktur class SinglyLinkedList yang dikembangkan gak dikasih variabel `tail` atau variabel terakhir (atau biasa disebut pointer rujukan untuk menunjuk entri data terakhir secara langsung), sistem harus mendatangi setiap node yang ada, berjalan dari `head` satu per satu pake iterasi `while` hingga menyentuh akhir (traversal yang berbanding lurus dengan parameter N jumlah data).

3. **Menghapus data berdasarkan id (`delete_by_id`)**
   - **O(N)**
   - **penjelasan** Proses penghapusan bergantung pada pencarian ID yang dituju. Komputer harus membaca record list secara linier mulai dari awal. Jika letak ID yang dihapus berada di node terakhir, maka loop harus bertumpu sampai akhir ekor sebelum me-re-route `current.next` menuju titik yang disisakan.

4. **Mencari data berdasarkan id (`search_by_id`)**
   - **O(N)**
   - **penjelasan** Sama dengan iterasi sebelumnya (Penghapusan). Sistem mencari letak node spesifik dengan memindai atribut `current.id` bersama deretan pointer satu demi satu dari gerbong data pertama.

5. **Menampilkan seluruh data (`display_all`)**
   - **O(N)**
   - **penjelasan** Menampilkan list mewajibkan program berjalan mengunjungi masing-masing node mulai node depan (`head`) sampai ke ujung memori `None` (none karena memang tidak mematenkan varaibel `Tail` karena O(n)), kemudian men-cetak *values* yang ada dalam datanya pada masing-masing iterasi persis sebanyak N ukuran dari *linked list*.

6. **Menghitung jumlah node (`get_size`)**
   - **O(1)**
   - **penjelasan** Program ini menginisialisasikan dan memperbarui manual bantuan properti `self.size` setiap kali data berhasil dikurangi maupun ditambah. Oleh sehingga, sewaktu fitur kalkulasi agregasi ini dipanggil, pembedahannya cukup nge-*return* nilai seketika milik variabel `self.size` (tanpa menavigasi iterasi `while`).

## Pengembangan Program: Tambahan Fitur JSON

Awalnya linked list di program ini tuh mayan ngeselin — setiap program ditutup, semua data task yang udah diinput bakal ilang gitu aja. Soalnya linked list nyimpen data di RAM, sifatnya volatile alias sementara. Jadi tiap buka program lagi ya harus input dari awal. Nah buat ngatasin itu, saya nambahin `tasks.json` sebagai tempat nyimpen data secara permanen di disk.

Cara kerjanya simpel: setiap ada perubahan di linked list (nambahin task, hapus, atau tandai done), program langsung nulis ulang isi linked list ke file JSON itu lewat fungsi `save_to_json`. Dan pas program pertama kali dijalanin, hal pertama yang dilakuinnya sebelum masuk menu adalah manggil `load_from_json` — baca isi JSON, terus masukin satu-satu ke dalam linked list. Jadi user ngerasa datanya "masih ada" padahal sebenernya di-rebuild tiap sesi.

```
jalanin program → load_from_json() → linked list keisi dari file
user lakuin sesuatu (tambah/hapus/done) → save_to_json() otomatis kepanggil
program ditutup → data aman di tasks.json
jalanin lagi → load balik → lanjut dari mana tadi berhenti
```

Satu hal yang perlu dicatat soal `load_from_json`: pas lagi loading, dia manggil `add_last` dengan parameter `silent=True`. Itu supaya program gak nge-print notifikasi "task ditambahkan di AKHIR" berkali-kali waktu loading — karena kalau task yang tersimpen ada banyak, notifikasinya bakal muncul tumpuk-tumpukan sebelum masuk menu, dan itu agak annoying.

### Perubahan di Bagian Tampilan Task

Selain JSON, ada perubahan yang cukup kerasa di bagian display. Menu 5 yang tadinya "Tampilkan Semua Task" sekarang dipecah jadi dua pilihan berbeda:

- **Menu 5** sekarang cuma nampilin task yang statusnya `Pending` atau `Doing` — intinya yang belum beres. Task yang udah `Done` sengaja gak ikut nongol karena kalau udah kelar ya ngapain masih nemenin task yang belum dikerjain, malah bisi.
- **Menu 6** nampilin semuanya tanpa filter, termasuk yang udah Done — berguna kalau mau liat histori atau ngecek apakah data di JSON udah tersinkron dengan bener.

### Fungsi Baru: `mark_done`

Sebelumnya kalau task udah selesai, satu-satunya cara nandainnya adalah hapus dulu terus masukin ulang dengan status Done. Boros langkah. Makanya ditambahin fungsi `mark_done(task_id)` yang tinggal masukin ID-nya, langsung `status`-nya ganti jadi `"Done"`, dan otomatis tersimpen ke JSON.

### Analisis Big-O Fungsi JSON

7. **Muat data dari file (`load_from_json`)**
   - **O(N²)**
   - **penjelasan** Fungsi ini baca semua task dari JSON terus masukin satu-satu ke linked list lewat `add_last`. Nah karena `add_last` sendiri butuh traversal O(N) tiap dipanggil, dan ini dipanggil sebanyak N kali (satu per task), total worst case-nya jadi O(N²). Tapi dalam konteks program to-do list biasa yang jumlah task-nya gak bakal ratusan ribu, ini bukan sesuatu yang perlu dikhawatirin secara praktikal.

8. **Simpan data ke file (`save_to_json`)**
   - **O(N)**
   - **penjelasan** Tiap kali dipanggil, fungsi ini traverse linked list dari `head` sampai ujung (`None`), kumpulin semua node jadi list Python, terus tulis semuanya ke file JSON sekaligus. Satu kali jalan lurus dari depan ke belakang, makanya O(N) — berbanding lurus sama jumlah task yang ada.

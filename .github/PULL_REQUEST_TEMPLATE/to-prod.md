## Release
- PR fitur yang masuk dalam release ini: #
- Tanggal rencana deploy:

## Bukti UAT
<!-- Lampirkan evidence UAT di workspace DEV: output, jumlah baris, log eksekusi -->
- [ ] Fungsi berjalan sesuai harapan
- [ ] Data yang dihasilkan sudah benar
- [ ] Eksekusi notebook/pipeline berhasil
- [ ] Tidak ada regresi pada proses lain

## Pre-release checklist
- [ ] Item yang akan di-deploy sudah jelas (deploy selektif)
- [ ] Deployment rule default lakehouse sudah diatur untuk notebook baru
- [ ] Active value set Variable Library di PROD adalah PROD
- [ ] Dampak perubahan skema ke downstream sudah dicek
- [ ] Schedule di PROD sudah dicek

## Rencana rollback
<!-- Untuk perubahan yang menyentuh data, catat tabel dan nomor versi sebelum deploy (DESCRIBE HISTORY) -->
| Tabel | Versi sebelum deploy |
|---|---|
| | |

## Setelah deploy (diisi Lead)
- Catatan di Deployment Pipeline:
- [ ] Verifikasi pasca-release selesai

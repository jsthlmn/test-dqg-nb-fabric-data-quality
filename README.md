# test-dqg-nb-fabric-data-quality

Repo test untuk simulasi Fabric Git integration DEV dan PROD tim DQG, meniru setup repo dqg-nb-fabric-data-quality.

## Struktur

| Folder | Isi |
|---|---|
| fabric/ | Item Fabric yang disinkronkan dari workspace. Dikelola Fabric, jangan diedit manual |
| docs/ | SOP, checklist, catatan release, catatan test |
| .github/ | PR template dan CODEOWNERS. Folder workflows/ untuk GitHub Actions nanti |

## Branch

| Branch | Fungsi | Terhubung ke |
|---|---|---|
| feature/* | Pengembangan per fitur | Workspace DEV (sementara) |
| dev | Integrasi, sudah di-review | Workspace DEV |
| prod | Baseline production | Workspace PROD |

Alur: feature/* ke PR dev, UAT di DEV, PR dev ke prod, lalu Deployment Pipeline DEV ke PROD.

PR ke dev otomatis memakai template default. Untuk PR dev ke prod, tambahkan ?template=to-prod.md di URL halaman compare.

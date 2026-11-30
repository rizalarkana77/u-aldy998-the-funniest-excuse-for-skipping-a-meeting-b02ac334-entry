#!/usr/bin/env python3
"""Program entri kecil: keluarkan satu kalimat alasan ke berkas teks.

Skrip ini sengaja dibuat sederhana dan sepenuhnya deterministik.
Ia hanya memakai pustaka standar Python, tidak mengambil data dari
jaringan, dan selalu menghasilkan keluaran yang sama setiap kali
dijalankan, kapan pun dan di mana pun.
"""

import os
from pathlib import Path


KALIMAT_ENTRI = (
    "Sorry, my houseplant started a union and today is our first "
    "mandatory no-meeting solidarity break."
)


def tulis_entri() -> None:
    # Folder tujuan ditentukan lewat variabel lingkungan, dengan
    # nilai bawaan /output bila variabelnya tidak diset.
    folder_keluaran = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    # Pastikan foldernya ada sebelum menulis apa pun.
    folder_keluaran.mkdir(parents=True, exist_ok=True)

    berkas_tujuan = folder_keluaran / "entry.txt"
    berkas_tujuan.write_text(KALIMAT_ENTRI + "\n", encoding="utf-8")


if __name__ == "__main__":
    tulis_entri()

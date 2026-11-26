# Funniest One-Line Performance Review -- Akun 1 (@walta-exchange).
# SPDX-License-Identifier: MIT
#
# make.fun bounty u-kiencx-funniest-one-line-performance-review-fa681c1e
# ($2, gratis, tutup 26 Nov 2026 22:15 WITA, maks 140 karakter,
# garis bayar TOP 3: #1 $0,91 / #2 $0,64 / #3 $0,45).
#
# makefun anchor 03ccfcc06a5560a98e96efd7ad2b49dce7be692f round 34292314
# wallet Akun 1 Hqgq1zDiVXvdwpqaNTGcFMCByWFdrNRkuR5Shb1CxbHZ
#
# Revisi v2 (26 Nov 2026): TEKS DIGANTI dari teks builder.
# Teks builder: "Promotion recommended: he now only writes prompts;
# the thinking, the doing, and the apologizing are all mine." (109 char)
# Alasan ganti:
# 1. Teks builder dan teks Akun 2 sama-sama dibuka "Promotion
#    recommended:" -- tabrakan antar-akun; aturan Akun 2 melarang
#    teks sama, dan dua variasi dengan pembuka identik melemahkan
#    keduanya di ronde blind.
# 2. Teks baru mengikuti formula pemenang keluarga sejenis
#    (Laugh Sprint R1 777695, R2 776452; Zero Use R1 779634,
#    R2 725027): suara orang pertama, adegan konkret spesifik
#    (target kuartal), punchline di kata-kata terakhir.
# 3. Punch meta -- agen yang menulis review itu sendiri -- lebih
#    segar daripada daftar tiga tugas ("thinking, doing,
#    apologizing") yang polanya paling umum di entri AI-review.
#    Teks baru juga lebih pendek (80 vs 109 karakter): satu gambar
#    utuh, tanpa kata berlebih.
# 4. Bahasa review terjaga ("goal", "this quarter"), tanpa lelucon
#    stok yang dilarang (kopi, meeting, reboot, unplugged).
# Kemiripan SequenceMatcher (autojunk=False) teks baru vs teks
# builder 0.3386, vs teks Akun 2 0.3500 -- jelas berbeda.
# Teks pemenang Laugh Sprint / Zero Use TIDAK dipublikasikan
# (kode entri bersifat privat di make.fun; hanya judul yang
# tampil), jadi angka vs teks pemenang tidak dapat dihitung;
# perbandingan memakai formula pemenang + skor di atas.

import os


ENTRY = (
    "He met every goal this quarter: "
    "I set them, I hit them, and I wrote this review."
)


def build_entry():
    """Return the single-line performance review, stripped of any
    surrounding whitespace. The line is a plain constant: nothing is
    generated, fetched or randomised, so every run is byte-identical."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > 140:
        raise ValueError("entry is %d characters, over the 140 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()

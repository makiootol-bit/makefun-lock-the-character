# Lock the Character, Lock the Look — entri make.fun

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/makiootol-bit/makefun-lock-the-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/makiootol-bit/makefun-lock-the-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entri untuk bounty make.fun **"Lock the Character, Lock the Look"**
(https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

- Hadiah: $2, 1 tempat dibayar (juara 1)
- Biaya masuk: gratis (terverifikasi `entryFeeUsd` null + fee show 404
  `no_entry_fee`)
- Tutup: Selasa 15 Des 2026, 12:00 UTC = 19:00 WIB
- Syarat (dari brief kit resmi):
  - Satu formula video AI yang bisa dipakai ulang untuk cerita animasi pendek,
    karakter orisinal tetap dikenali di semua shot, suara stabil, hasil akhir
    rapi; maksimal 1.000 karakter
  - Enam blok wajib: reference sheet + identity anchors, template prompt
    shot, aturan continuity, sound, quality control, checklist troubleshooting
  - Program `main.py` di root repo, tanpa network; jalan 2x harus
    byte-identik; output dibaca dari `/output/entry.txt`
  - Repo GitHub publik + LICENSE OSI (MIT) + transkrip sesi (bundle) wajib
    saat submit

## Formulanya (974 karakter, 7 baris)

> KIKO FORMULA: robot cat, matte mint shell, amber round eyes, red scarf, left-ear rivet, stubby legs, 2.5-head body.
> 1) REF: front/profile/back, 6 poses+6 expressions, plain bg. Fixed anchor: "Kiko, mint robot cat, amber eyes, red scarf, ear rivet". Palette #A8D8C8/#F2A541/#D64541.
> 2) SHOT: [anchor]+[one action]+[place]+[wide/medium/close]+[28/35/50mm]+[5600K key light]+[flat cel]. Negative: human,fur,extra limbs,logo,deformed eyes.
> 3) CONTINUITY: seed 777; ref imgs every shot 0.7-0.85; LoRA/adapter 0.8; scarf always on; prop/bg bible IDs (BG01 kitchen); end-frame=next start-frame.
> 4) SOUND: childlike synth, formant+15%, ≤160wpm; dialogue 2.5 words/sec; mouth shapes A/E/I/O/U; ambience -26dB, music -20dB sidechained, SFX on contact frames.
> 5) QC: gen 720p→upscale 1440p, interpolate 24fps, anti-flicker, inspect eyes/hands; export 1080x1920 H.264 16Mbps, -14 LUFS.
> 6) FIX: drift→raise ref; color shift→add hex; flicker→lower motion; lip off→±100ms; blur→re-upscale.

## Cara kerja

- `main.py` (Python 3, tanpa library luar, tanpa internet) menulis formula
  tetap di atas ke `output/entry.txt` (coba `/output/entry.txt` dulu, fallback
  lokal).
- Deterministik: dijalankan 2x hasilnya byte-identik, karena tidak ada random,
  waktu, atau input lain.
- Tidak ada API key, tidak ada kredensial, tidak ada biaya di dalam kode ini.

## Verifikasi (dijalankan 14 Des 2026)

```bash
cd ~/workspace/make-fun/entries/lock-the-character
python3 main.py
sha256sum /output/entry.txt   # run 1
python3 main.py
sha256sum /output/entry.txt   # run 2 — harus sama dengan run 1
cat /output/entry.txt
```

SHA-256 output (kedua run identik, juga identik sebelum dan sesudah revisi
struktur `main.py`):
`f436857dffc86ab0ef0ba1d4ee2c15c3c40e4472a8f1718e047d2d6c9fc85462`

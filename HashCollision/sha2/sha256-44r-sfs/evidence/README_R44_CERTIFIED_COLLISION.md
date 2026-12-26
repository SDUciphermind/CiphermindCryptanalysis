# Certified 44-Round SHA-256 Semi-Free-Start Collision Evidence

- **Target:** 44-round SHA-256 compression function (`start_step = 0`, rounds `0..43`, full Davies–Meyer feed-forward)
- **Attribution:** Independent agent-discovered 44-round collision (`QUAD-106`, no interior zeros); not claimed as a first result. Concurrent 44- and 45-round SFS collisions were reported by Prof. Hongbo Yu's team at Tsinghua University (Wishful Cryptanalysis team, `DayanCryptoLab/WishfulCryptanalysis`, Dec 2026).
- **Witness:** `R44_CASCADE_COLLISION_WITNESS.json` (SHA-256 `5ddd94f4dd154d58c995d7d17aa2e48e90928a0ba2b52c11cde99c84fc33297e`)
- **Common 256-bit digest:** `7590933fc32a5d6ade348abb09dcf7c3bba4e3dd716d7de1bb63ca6f78e577b7`
- **Hardware & Runtime:** Single NVIDIA GeForce RTX 3060 GPU (8 GB VRAM, OpenCL 3.0 JIT), 738.811 s live run across 74 Mega-Leaves (360 s reusable GPU schedule prep, < 1 s CPU verification)
- **Standalone verification:** Run `python -I -B verify_r44_independent.py` or `python verify/verify_all.py` inside this directory (Python 3 standard library only, zero imports, constants derived from prime cube roots).

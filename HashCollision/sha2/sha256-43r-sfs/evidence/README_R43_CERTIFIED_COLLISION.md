# Certified 43-Round SHA-256 Semi-Free-Start Collision Evidence

- **Target:** 43-round SHA-256 compression function (`start_step = 0`, rounds `0..42`, full Davies–Meyer feed-forward)
- **Witness:** `R43_CASCADE_COLLISION_WITNESS.json` (SHA-256 `cb2ae836b9e9a3d560937b2438cc31f57dd23c47b0f7e9d3369a60c6f8215ac0`)
- **Common 256-bit digest:** `07c282f73240d54a031830a8a1c8b93f521dce16bafdc598d9aa4ab178a4b891`
- **Hardware & Runtime:** Single NVIDIA GeForce RTX 3060 GPU (8 GB VRAM, OpenCL 3.0 JIT), 294.15 s end-to-end across 96 Mega-Leaves (10.3 s CPU preprocessing, < 1 s CPU verification)
- **Standalone verification:** Run `python -I -B verify_r43_independent.py` or `python verify/verify_all.py` inside this directory (Python 3 standard library only, zero imports, constants derived from prime cube roots).

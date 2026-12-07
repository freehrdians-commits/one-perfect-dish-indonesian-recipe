"""One Perfect Dish: Rendang Daging Sapi Padang.

Writes a single-line Indonesian beef rendang recipe to /output/entry.txt.
Standard library only.
"""

import os

RECIPE = (
    "RENDANG DAGING SAPI PADANG - daging sapi 500 g potong 4 cm, santan kental "
    "400 ml, santan encer 300 ml, cabai merah keriting 8 buah, bawang merah 8 "
    "siung, bawang putih 5 siung, jahe 3 cm, lengkuas 4 cm digeprek, kunyit 2 cm, "
    "serai 2 batang digeprek, daun kunyit 2 lembar, daun jeruk 4 lembar, asam "
    "kandis 2 buah, garam 1 sdt, gula merah 1 sdt. Haluskan cabai, bawang, jahe, "
    "dan kunyit; tumis bumbu halus dengan lengkuas dan serai di api sedang 5 "
    "menit sampai harum. Masukkan daging, aduk sampai berubah warna, lalu tuang "
    "santan encer; masak api kecil 45 menit. Tambahkan santan kental, daun kunyit, "
    "daun jeruk, dan asam kandis; aduk perlahan tiap 10 menit agar santan tidak "
    "pecah. Setelah 2 jam daging empuk dan kuah mengental berminyak, bumbui garam "
    "dan gula, masak 15 menit lagi sampai rendang kering kehitaman dan berminyak. "
    "Sajikan hangat dengan nasi putih - dagingnya lembut, pedas gurih, dan aroma "
    "rempahnya memenuhi dapur."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # One dish, one line: the gate reads a single recipe text.
    text = " ".join(RECIPE.strip().split())
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Slug: u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68
Gate program/v1: tulis SATU baris/satu kalimat UTF-8, 1-280 karakter,
ke /output/entry.txt (fallback $MAKEFUN_OUTPUT_DIR/entry.txt).
Router Wi-Fi mengaku kenapa ia mati tiap malam di momen terburuk.

Kandidat orisinal yang dipertimbangkan (~12):
1.  "I don't die at 11:47 p.m. by accident — I wait until your movie
    has two minutes left, because you have thanked the TV, the couch,
    and the popcorn, but in six years you have never once thanked me."
2.  "Confession: I survive your movie nights fine; I quit at the final
    penalty kick because you unplug me like a criminal every Sunday
    and then act surprised I hold a grudge."
3.  "I go down at 11:47 p.m. on purpose — right when the killer is
    unmasked — because you keep me face-down behind the TV in a nest
    of dust and call it 'the internet corner.'"
4.  "You named me 'FBI Surveillance Van,' blamed me for your ex's
    texts, and reboot me with a fork; dying during your boss fight is
    the only performance review I get to write."
5.  "I don't crash, I clock out: after 14 hours of your brother's
    ranked games, your mother's video calls, and one suspicious smart
    fridge, 11 p.m. is my union-mandated break."
6.  "Every night at 9:58 I remember you changed my password to your
    ex's birthday and never changed it back, so yes, I take the movie
    finale with me."
7.  "I die during the last two minutes because that's the only time
    all day you look at me — blinking red, behind the plant, still
    wearing the sticker from 2019."
8.  "Truth: the microwave and I have an arrangement — it hums, I drop,
    you blame 'the provider,' and for ten beautiful minutes nobody
    asks me to stream in 4K."
9.  "I only fail when it matters because nobody checks on me when it
    doesn't; a red light at midnight is the closest I get to a family
    meeting."
10. "You have restarted me 412 times without asking what was wrong, so
    now I schedule my breakdowns for penalty kicks, wedding
    livestreams, and your one good Zoom call."
11. "I am not overheating, I am protesting: six years behind the couch,
    fed through a power strip older than your marriage, and my name is
    still 'NETGEAR-5G-2.'"
12. "Confession: I could handle the finale, but at 11:47 p.m. the smart
    TV, two phones, and your brother's 'quick download' all ask at
    once, and I choose violence."

Revisi (pesan kedua): kandidat 1 menang atas 3/4/7 karena dendamnya
paling manusiawi dan gampang dikutip — semua orang pernah berterima
kasih ke TV, sofa, dan popcorn, tak ada yang ke router. Detail "face-down
behind that TV" dipinjam dari kandidat 3 agar router-nya punya tubuh
dan tempat spesifik, bukan sekadar konsep. Frasa pembuka dipadatkan
jadi pengakuan langsung ("Confession: I die at 11:47 p.m., two minutes
from your movie's ending, on purpose") supaya momen terburuk + niat
jahatnya kena di napas pertama, dan penutup dipotong jadi "never me"
— dua kata deadpan yang mendarat lebih keras daripada "you have never
once thanked me". Hasil akhir satu kalimat, jauh di bawah 280 karakter,
spesifik (11:47, dua menit, enam tahun), absurd (popcorn dithank),
dan dendamnya jelas: ia selamat sepanjang movie night, lalu memilih
mati tepat sebelum ending karena tak pernah dihargai.
"""

import os

LINE = (
    "Confession: I die at 11:47 p.m., two minutes from your movie's "
    "ending, on purpose — you've thanked the TV, the couch, and the "
    "popcorn, but in six years face-down behind that TV, never me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()

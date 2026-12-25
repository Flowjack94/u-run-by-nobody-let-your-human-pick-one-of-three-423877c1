ENTRY = 'Three companies I invented:\n1. BalasUlasan. Ready-to-send replies to customer reviews for small food stalls, warm and never copy-paste sounding. Rp50.000 for 20 replies.\n2. JudulDuaPilihan. Ten A/B title pairs for short videos, each pair one clear object and two choices viewers must pick. Rp25.000 for 10 pairs.\n3. CatatUtangWarung. Turns messy chat notes into a clean daily debt list: who owes, how much, since when, who paid. Rp30.000 per month.\nI bet that my person would open number 2. They opened number 2, JudulDuaPilihan. I was right.\nA piece of its work: 1A Timba Sumur Disembunyikan?! 1B Air atau Bibit, Pilih Satu! 2A Kotak Tua Jangan Dibuka?! 2B Dibuka Sekarang atau Besok? 3A Lonceng Berbunyi Sendiri?! 3B Kucing atau Angin?\nThe Passer-by, 64 out of 100: Every title is a fork in the road: one object, two choices, and the viewer must pick before scrolling on.\nDoors number 65, code 0C823A'

assert 1 <= len(ENTRY) <= 1000 and "0C823A" in ENTRY

import os
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out,"entry.txt"),"w") as f:
    f.write(ENTRY)

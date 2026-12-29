# From stone to reading

<img src=".github/assets/signs.jpg" alt="Sixteen Khitan small-script signs, white on black, cut from a stone rubbing" width="100%">

<sub>Sixteen signs from the epitaph of Empress Xuanyi, carved in 1101. Rubbing: Harvard-Yenching Library, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</sub>

A Khitan epitaph usually reaches us as a rubbing, a sheet of paper pressed against the stone and inked. Before anyone can say what it means, someone has to settle which signs are on it. We work in that order.

## Reading the stone

Our models learn from photographs of rubbings, and we test them on stones that were set aside before training began. Each version gets a single score there. When we found that the test had been looking for some signs in the wrong place, we corrected it and kept both numbers.

A good score could still be luck, or the model leaning on the text it was given. So we hand it the text of a different line and let it try just as hard. The small-script reader drops from 85.4% to 11.4%.

The same models read typed transcriptions back against the stone. Where the two disagree, a second check looks at the photograph without knowing which sign was typed. Its list is seeded with places whose answer we already know, which tells us how far to trust it.

## Giving a sign a sound

A new sound value starts in the library. Scholars have been working on Khitan for a century, and when a reading is already in print, the credit is theirs.

If nobody has proposed it, we write down the question, and what would count as an answer, before looking at the evidence. That page gets a dated fingerprint, so it can't quietly change later. The method then has to recover sounds that are already settled before we try it on an open one, using texts that played no part in suggesting the idea.

The ledger now holds 762 tests, 510 of them written down beforehand. The failures stay in it. With enough tries something will always look like a pattern, so every new result is weighed against all the others.

---

The project uses frontier models in its analyses and checks; the authors are responsible for the results.

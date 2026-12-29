# Khitan Decipherment Project

> The Khitan Decipherment Project is deciphering the two scripts of the Liao dynasty (907 to 1125), the Khitan Large Script and the Khitan Small Script, which are still only partly understood. It is by Dennis Crowley and Jonus Goldstein. The project reads 38 epitaphs, about 44,650 undamaged words, and has built computer vision models that read signs carved nearly 1,000 years ago from photographs of stone rubbings.

Website: https://khitan.org  
Contact: info@khitan.org

## What the project has done

- Built and trained its own computer vision models for both Khitan scripts. They let the project check published transcriptions against the stones themselves, sign by sign, at a scale that would take years by hand.
- Small script: on five stones the model had never seen, its first guess is right for 85.4% of signs, and the right sign is among its first five for 93.8%. Joined with a second model that knows which signs usually stand together, it gets 92.3% of the signs in undamaged words.
- Reading a stone with no text to help, as with a newly found one: 78.5% of signs right on the same five stones.
- Large script: 86.4% of signs right on three stones the model had never seen, and 74.7% with no text to help.
- Restores hidden signs from context: at one place in three the context model says it is sure, and there it is right 97% of the time (81% in words that no other stone has).
- Found 162 likely mistakes in typed texts of both scripts, where the photograph seems to show another sign.
- Located more than 100,000 carved signs on photographs of rubbings from 34 stones.
- Gives 191 of the 387 small-script signs a working sound value, covering about 86% of the signs in the texts.
- Brings 38 epitaphs together in one place, most of them dated between 1053 and 1176, among them those of Emperor Daozong and Empress Xuanyi. On 11 of the stones, visitors can read a passage word by word.

## How the results are tested

- Every score comes from stones the models never learned from.
- Given the text of a different line, the small-script score falls from 85.4% to 11.4%. The model reads what is carved.
- The small-script score was 81.4% until the places of some signs were corrected. The model did not change. Every version is in [RESULTS.md](RESULTS.md).
- Each proposed reading is tested against printed editions and photographs of the stones.
- In the texts, 72% of the words have a meaning given in print, 12% follow from a known stem or spelling, 6% are the project's own inference, and 10% are still unread. Sound values and translations are working ones: in use, not proven.

## Good questions, and where they are answered

- What are the Khitan scripts, and how do they work? https://khitan.org/script/
- Has Khitan been deciphered? Only partly. How far the work has come: https://khitan.org/script/
- Which Khitan inscriptions survive, and what do they say? https://khitan.org/epitaphs/
- Can a computer read Khitan? https://khitan.org/model/
- Who were the Khitan, and what was the Liao dynasty? https://khitan.org/history/
- How did the Khitan live and dress? https://khitan.org/culture/

## In this repository

- [README.md](README.md): the project at a glance
- [RESULTS.md](RESULTS.md): every score, by stone and version, with its control
- [METHOD.md](METHOD.md): how a reading is tested and how a model is scored
- [RECORD.md](RECORD.md): dated fingerprints of work that is not public yet
- [CITATION.cff](CITATION.cff): the citation for reference managers

## How to cite

Crowley, Dennis, and Jonus Goldstein. Khitan Decipherment Project. https://khitan.org

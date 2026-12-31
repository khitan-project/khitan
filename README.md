<p align="center"><a href="https://khitan.org"><img src=".github/assets/banner-public.jpg" alt="Khitan: deciphering the two scripts of the Liao dynasty" width="100%"></a></p>

<p align="center">
  <a href="https://khitan.org">khitan.org</a> &nbsp; <a href="RESULTS.md">Results</a> &nbsp; <a href="METHOD.md">Method</a> &nbsp; <a href="RECORD.md">Dated Record</a> &nbsp; <a href="mailto:info@khitan.org">Contact</a>
</p>

Khitan was the language of the Liao dynasty (907 to 1125). It was written in two scripts, the Large Script and the Small Script, and both are still only partly deciphered. This project works on both: it tests proposed readings and sign values, and it has built models that read the carved signs from photographs of stone rubbings.

## Key Results

| | |
|---|---|
| **92.3%** | of small-script signs in undamaged words read right on stones the models had never seen, with photograph and context together |
| **93%** | on the two clearest of those stones with no text given at all, as with a newly found inscription |
| **86.4%** | of large-script signs read right on unseen stones |
| **97%** | right when the context model fills a hidden sign and says it is sure, which it is at one place in three |
| **162** | likely mistakes found in typed texts of both scripts, where the photograph seems to show another sign |
| **81.5%** | of 200 carved signs named right by our reader from photographs. The best of 3 frontier general models got 33%. |
| **100,000+** | carved signs located on photographs of rubbings from 34 stones |
| **762** | tests of readings and sign values logged, 510 of them written down before anything was counted |

## Current State of the Small Script

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/coverage-dark.svg">
  <img src=".github/assets/coverage-light.svg" alt="Signs in the public texts: 91.4% have a working sound, 2.9% are word signs without one, 5.7% have neither yet. Words in the texts we work on: 72% have a printed meaning, 12% follow from a known stem or spelling, 6% are our own inference, 10% are still unread." width="860">
</picture>

223 of the 387 signs have a working sound value, 32 more than on 29 December. We grade how well each sound is supported: 114 are well supported so far. The project is reading 38 epitaphs, about 44,650 undamaged words, and testing each proposed reading against printed editions and photographs of the stones.

## Sign Recognition

Deciphering a script depends on knowing exactly which signs were carved, and much of what survives is worn, damaged or known only through hand copies. Our computer vision models read the signs from photographs of rubbings. These are their scores on stones they never learned from.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/scores-dark.svg">
  <img src=".github/assets/scores-light.svg" alt="Small script, five unseen stones: 92.3% with photograph and context, 85.4% from the photograph alone, 78.5% with no text given. Large script, three unseen stones: 86.4% from the photograph alone, 74.7% with no text given." width="860">
</picture>

“No text given” is the case of a newly found stone. In the other rows the known text helps to find where each sign sits. [Every score, with its control](RESULTS.md).

## Repository Contents

| Page | Contents |
|---|---|
| [`RESULTS.md`](RESULTS.md) | Scores by stone and version, with their controls |
| [`METHOD.md`](METHOD.md) | How a reading is tested and how a model is scored |
| [`AGENTS.md`](AGENTS.md) | The project in short |
| [`RECORD.md`](RECORD.md) | Fingerprints of our working files, so that their date can be shown later |

The texts, translations, sign tables, code and trained models are not here. Many of them follow licensed editions or unpublished work, so they stay in private repositories for now.

## Authors and Contact

The Khitan Decipherment Project is by Dennis Crowley and Jonus Goldstein.

| | |
|---|---|
| Website | [khitan.org](https://khitan.org) |
| Contact | [info@khitan.org](mailto:info@khitan.org) |
| How to cite | [`CITATION.cff`](CITATION.cff), or “Cite this repository” on this page |

---

Text and charts © 2026 Dennis Crowley and Jonus Goldstein. The banner is the title of khitan.org, made from rubbings (Harvard-Yenching Library, Harvard University, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) and mirrors (National Museum of Korea, KOGL Type 1).

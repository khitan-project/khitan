# Results

As of 29 December 2026. Every score is on stones the models never learned from.

## Reading the small script

Five stones, 11,923 signs.

| Version | First guess right | In the top five |
|---|---|---|
| 1 | 73.0% | 86.2% |
| 2 | 80.9% | 89.9% |
| 3 | 81.4% | 90.2% |
| 3, with the places of some signs corrected | **85.4%** | **93.8%** |

The model did not change between the last two rows. On some lines the signs had been looked for in the wrong spot.

| Stone | From the photograph | With no text given |
|---|---|---|
| Yelü Heluwo | 96.5% | 93.1% |
| Empress Xuanyi | 96.3% | 93.2% |
| Yelü Yongning | 88.0% | 83.1% |
| Xiao Taishan and Princess Yongqing | 83.1% | 76.5% |
| Yelü Pusuli, badly worn | 65.0% | 48.3% |
| **All five** | **85.4%** | **78.5%** |

“From the photograph” means that the known text helps to find where each sign sits. “With no text given” is the case of a newly found stone: the program finds the words and the signs by itself.

**Control.** Given the text of another line of the same stone, the model gets 11.4%. It reads what is carved.

## Reading with context

A second model has learned which signs usually stand together.

- **Joined with the photograph,** it reads 92.3% of the signs in undamaged words, against 85.7% from the photograph alone, and 86.4% of whole words.
- **On its own,** it can fill a hidden sign from the words around it: 65.1% on the first guess and 85.2% within five, out of 387 signs. At one place in three it says that it is sure, and there it is right 97% of the time (81% in words that no other stone has).

## Reading the large script

Three stones.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/large-dark.svg">
  <img src=".github/assets/large-light.svg" alt="Yelü Zhun 90.4% with the text known and 81.0% with no text given; Princess of Yongning 88.5% and 77.6%; Xiao Xiaozhong 69.7% and 48.9%." width="860">
</picture>

Together 86.4% with the text known and 74.7% with no text given. With the text of another line the reader gets 12.4%.

## Checking typed texts against the stone

The models raised places where the photograph seems to show another sign than the typed text. A separate automatic check then went over them blind, mixed with places of known answer, and 162 stand: 126 in the small script and 36 in the large. Where that check gave a firm answer on the known places, it was right about 96% of the time. The 162 are likely mistakes, not proven ones, and wait for review.

## What these numbers cannot show

- They compare the models with typed texts, and typed texts have mistakes of their own. The large-script texts were mostly typed by software.
- With no text given, 67% of small-script words are cut in the right place.
- The columns of a new stone are marked by hand.
- The scores say how well signs are recognised, not what the words mean.

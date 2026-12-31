# Results

As of 31 December 2026. Every score is on stones the models never learned from. A sign counts as right when it matches the typed text.

## Small Script

The small-script model was tested on five stones with 11,923 signs.

| Version | First guess right | In the top five |
|---|---|---|
| 1 | 73.0% | 86.2% |
| 2 | 80.9% | 89.9% |
| 3 | **85.4%** | **93.8%** |

Version 3 also uses corrected sign positions. Versions 1 and 2 were scored before that correction.

| Stone | From the photograph | With no text given |
|---|---|---|
| Yelü Heluwo | 96.5% | 93.1% |
| Empress Xuanyi | 96.3% | 93.2% |
| Yelü Yongning | 88.0% | 83.1% |
| Xiao Taishan and Princess Yongqing | 83.1% | 76.5% |
| Yelü Pusuli, badly worn | 65.0% | 48.3% |
| **All five** | **85.4%** | **78.5%** |

“From the photograph” means that the known text helps to find where each sign sits. “With no text given” is the case of a newly found stone: once its columns are marked, the program finds the words and the signs by itself.

As a control, the model was given the text of another line from the same stone. Its accuracy fell to 11.4%, which shows that the result depends on the carved signs and not only on the supplied text.

## Context Model

A second model has learned which signs usually stand together. Combined with the photograph, it reads 92.3% of the signs in undamaged words, compared with 85.7% from the photograph alone, and it reads 86.4% of whole words correctly.

The context model can also restore a hidden sign from the words around it. Its first guess, out of 387 signs, is right in 65.1% of cases, and the right sign is among its first five in 85.2%. It reports high confidence at about one place in three, and those guesses are right 97% of the time, or 81% in words that occur on no other stone.

## Large Script

The large-script model was tested on three stones.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/large-dark.svg">
  <img src=".github/assets/large-light.svg" alt="Yelü Zhun 90.4% with the text known and 81.0% with no text given; Princess of Yongning 88.5% and 77.6%; Xiao Xiaozhong 69.7% and 48.9%." width="860">
</picture>

Over all three stones the model reads 86.4% of signs correctly when the text is known and 74.7% when no text is given. With the text of another line its accuracy falls to 12.4%.

## Our Reader and General AI Models

3 frontier general models and our small-script reader were given the same 200 signs from the five test stones and asked to name each one from its photograph. The general models also had a chart of all the signs and, in a second round, carved examples.

| Reader | First guess right | In the top five |
|---|---|---|
| Our reader, version 3 | **81.5%** | **90%** |
| Best general model, with carved examples | 33% | 55% |
| The other two, with carved examples | 22.5% each | 44% each |

Our reader also saw the signs around the marked one, as the others did. With everything but the marked sign hidden it named 74%. The signs had been located beforehand with our model and the known text, and every reader saw the same pictures.

## Sound Values

On 30 and 31 December, 32 of the 387 small-script signs that had no working sound were given one, so 223 now have a value. They cover 91.4% of the signs in the public texts, up from 86.4%, and 91.6% in all the texts we work on. In those texts, every sign of a word can be sounded in 73.8% of the words, up from 68.0%. In eight of the signs a vowel is still open, and words with those signs are not counted. Most of these sounds were first proposed in print by other scholars; what is added is the evidence for and against each one. Every sound is now graded: 114 of the 223 are well supported, and 41.4% of the words are written wholly with such signs.

## Related Languages

Khitan is related to Mongolic, so we tested whether Mongolic words can give back the sound of a hidden sign. They cannot by themselves. The sounds of 101 known signs were hidden and guessed from Mongolic words of the same meaning. The method answered for 46 signs and was right for 6, or 13%, where 60% had been set as the mark beforehand. With the meanings shuffled it was right for 1.7%, so the relationship shows, but too faintly to read a sign by.

## Transcription Errors

The models raised places where the photograph seems to show another sign than the typed text. A separate automatic check then went over them blind, mixed with places of known answer, and 162 likely mistakes stand: 126 in the small script and 36 in the large. Where that check gave a firm answer on the known places, it was right about 96% of the time.

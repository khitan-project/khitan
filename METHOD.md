# Method

<img src=".github/assets/signs.jpg" alt="Sixteen Khitan small-script signs, white on black, cut from a stone rubbing" width="100%">

<sub>Sixteen signs from the epitaph of Empress Xuanyi, carved in 1101. Rubbing: Harvard-Yenching Library, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</sub>

The project works in two stages. The first establishes which signs are carved on a stone. The second tests proposed sound values and readings for those signs.

## Sign recognition

Computer vision models are trained to recognise Khitan signs in photographs of ink rubbings. Their accuracy is measured on stones that were excluded from training, five in the small script and three in the large script. The evaluation includes:

- **A control with the wrong text.** The model is given the text of a different line from the same stone and the same freedom to place it. In the small script, accuracy falls from 85.4% to 11.4%, which shows that the result depends on the carved signs and not only on the supplied text.
- **A test with no text.** The model has to locate the words and signs itself, as it would on a newly discovered inscription.
- **Full reporting.** If a fault is found in the test procedure, the scores before and after the correction are both given.

The models are also used to compare typed transcriptions with the stones. Where a model and a transcription disagree, a second automatic check examines the photograph without being told which sign was typed. Items with known answers are included in order to estimate its error rate.

## Sound values and readings

Each proposed value is first compared with the published literature, and existing readings are credited to their authors. New proposals are tested in four steps:

1. The hypothesis, the test and the decision rule are recorded before the data are examined.
2. The method is calibrated on signs whose values are already established.
3. The proposal is evaluated on texts that were not used to develop it.
4. The result is entered in a shared ledger, whether or not it supports the proposal, and significance is corrected for multiple testing.

The ledger currently contains 762 tests, of which 510 were preregistered; the ledger marks which. Values that pass are adopted as working values.

---

The project uses frontier models in its analyses and checks; the authors are responsible for the results.

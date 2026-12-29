# Method

<img src=".github/assets/signs.jpg" alt="Sixteen Khitan small-script signs, white on black, cut from a stone rubbing" width="100%">

<sub>Sixteen signs from the epitaph of Empress Xuanyi, carved in 1101. Rubbing: Harvard-Yenching Library, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</sub>

The project works in two stages. The first establishes which signs are carved on a stone, and the second tests proposed sound values and readings for those signs.

## Sign Recognition

Computer vision models are trained to recognise Khitan signs in photographs of ink rubbings. Their accuracy is measured on stones that were excluded from training, five in the small script and three in the large script, and each result is examined in three ways:

- The test is repeated with the text of a different line from the same stone, which the model may place as freely as the correct one. In the small script, accuracy falls from 85.4% to 11.4%, which shows that the result depends on the carved signs and not only on the supplied text.
- The model is also tested with no text at all, so that it has to locate the words and signs itself, as it would on a newly discovered inscription.
- If a fault is found in the test procedure, the scores before and after the correction are both reported.

The models are also used to compare typed transcriptions with the stones. Where a model and a transcription disagree, a second automatic check examines the photograph without being told which sign was typed, and items with known answers are included in order to estimate its error rate.

## Sound Values and Readings

Each proposed value is first compared with the published literature, and existing readings are credited to their authors. A new proposal is then tested as follows:

- The hypothesis, the test and the decision rule are recorded before the data are examined.
- The method is calibrated on signs whose values are already established.
- The proposal is evaluated on texts that were not used to develop it.
- The result is entered in a shared ledger, whether or not it supports the proposal, and significance is corrected for multiple testing across the ledger as a whole.

The ledger currently contains 762 tests, of which 510 were preregistered; the ledger marks which. Values that pass are adopted as working values and are revised when new evidence requires it.

---

The project uses frontier models in its analyses and checks; the authors are responsible for the results.

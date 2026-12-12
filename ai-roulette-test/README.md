# Can an AI predict roulette?

A reproducible test by [SlotDrop](https://slotdropapp.com/ai-in-online-casinos.html), December 2026.

We simulated European roulette (37 pockets) with numpy's PCG64 random number generator and a fixed seed (20261212). Two machine learning models saw the last 20 results before every spin and had to predict the next one:

- a neural network (scikit-learn `MLPClassifier`, hidden layers 128 and 64), trained on 1,000,000 spins;
- a random forest (60 trees, max depth 16), trained on 300,000 spins.

Both were tested on 100,000 spins they had never seen.

## Results

| Model | Bet | Hit rate | Pure chance |
|---|---|---|---|
| Neural network | Exact number | 2.73% | 2.70% (1/37) |
| Random forest | Exact number | 2.72% | 2.70% (1/37) |
| Neural network | Red or black | 48.8% | 48.6% (18/37) |

Betting 1 unit straight-up on the network's pick each time returned −1.8% per bet over the test, against an expected −2.7% (the house edge). Both gaps are within normal random variation for 100,000 spins.

Each spin is drawn independently, so past results carry no information about the next one. A bigger model or more data would not change that.

## Rerun it

```
pip install numpy==1.26.4 scikit-learn==1.5.1
python3 ai_roulette_test.py
```

It takes about 90 seconds on a laptop and writes `ai_roulette_test-results.json`.

## Licence

CC BY 4.0. Please credit "SlotDrop" with a link to https://slotdropapp.com/ai-in-online-casinos.html.

Full article: [The Impact of AI on iGaming](https://slotdropapp.com/ai-in-online-casinos.html)

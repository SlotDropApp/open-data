"""Can an AI predict roulette? (SlotDrop, 12 Dec 2026)
European roulette, 37 pockets, drawn with numpy's PCG64 generator (seed fixed
so anyone can rerun it). Two models learn from the last 20 spins:
  - a neural network (scikit-learn MLPClassifier)
  - a random forest
trained on 1,000,000 spins, tested on 100,000 spins they never saw.
Targets: the exact number (chance = 1/37) and red/black (chance = 18/37).
"""
import json, time
import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier

REDS = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
rng = np.random.Generator(np.random.PCG64(20261212))
N_TRAIN, N_TEST, LAG = 1_000_000, 100_000, 20
spins = rng.integers(0, 37, N_TRAIN + N_TEST + LAG)

def windows(s):
    X = np.lib.stride_tricks.sliding_window_view(s[:-1], LAG)
    return X.astype(np.float32) / 36.0, s[LAG:]

X, y = windows(spins)
Xtr, ytr = X[:N_TRAIN], y[:N_TRAIN]
Xte, yte = X[N_TRAIN:], y[N_TRAIN:]
is_red = np.vectorize(lambda n: 1 if n in REDS else 0)
res = {"train_spins": N_TRAIN, "test_spins": int(len(yte)), "history_used": LAG, "seed": 20261212}

t = time.time()
mlp = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=15, random_state=1, early_stopping=False)
mlp.fit(Xtr, ytr)
res["nn_number_hit_rate"] = float((mlp.predict(Xte) == yte).mean())
rf = RandomForestClassifier(n_estimators=60, max_depth=16, n_jobs=-1, random_state=1)
rf.fit(Xtr[:300_000], ytr[:300_000])
res["rf_number_hit_rate"] = float((rf.predict(Xte) == yte).mean())
mlp2 = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=15, random_state=1)
yr_tr, yr_te = is_red(ytr), is_red(yte)
mlp2.fit(Xtr, yr_tr)
pred = mlp2.predict(Xte)
# a red/black bet loses on 0, whatever the model says
res["nn_redblack_hit_rate"] = float(((pred == yr_te) & (yte != 0)).mean())
res["chance_number"] = 1/37
res["chance_redblack"] = 18/37
# money: betting 1 unit straight-up on each predicted number (35:1)
gain = np.where(mlp.predict(Xte) == yte, 35, -1)
res["nn_straight_up_return_per_unit"] = float(gain.mean())
res["house_edge_expected"] = -1/37
res["seconds"] = round(time.time() - t)
print(json.dumps(res, indent=1))
json.dump(res, open(__file__.replace(".py", "-results.json"), "w"), indent=1)

import matplotlib.pyplot as plt
import pandas as pd

results_path = "results_gpFalse"
chains_path = f"{results_path}/22049_radvel_chains"

chains = pd.read_csv(f"{chains_path}.csv.bz2", compression="bz2")

ecc = chains["secosw1"] ** 2 + chains["sesinw1"] ** 2

plt.figure()
plt.hist(ecc, bins=50)
plt.xlabel("ecc")
plt.ylabel("n samples")
plt.savefig(f"{results_path}/ecc.png", dpi=250)

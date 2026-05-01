import pickle
import numpy as np
import matplotlib.pyplot as plt

with open("dataset/RML2016.10a_dict.pkl", "rb") as f:
    data = pickle.load(f, encoding='latin1')

X = []
y = []
snrs = []

for (mod, snr), samples in data.items():
    for sample in samples:
        X.append(sample)
        y.append(mod)
        snrs.append(snr)

X = np.array(X)
y = np.array(y)
snrs = np.array(snrs)

# for i in range(10):
#     print(f"\nSample {i}")
#     print("Signal:\n", X[i])
#     print("Modulation:", y[i])
#     print("SNR:", snrs[i])

sample=X[10]
plt.plot(sample[0],label="I(In Phase)")
plt.plot(sample[1],label="Q(Quadrature)")
plt.legend()
plt.show()
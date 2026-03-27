import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

date = pd.date_range("2023-01-01", periods = 10, freq = "ME")

vendite = [10, 20, 12, 15, 25, 22, 24, 28, 30, 35]

np.random.seed(42)

eta_clienti = np.random.randint(18,65,60)

spesa_media = eta_clienti * (sum(vendite) / len(vendite))

plt.figure(figure = (8,5))
plt.plot(date,vendite, marker = "o", color = "red", linewidth = 2, linestyle = "--", label = "vendite" )
plt.title("Andamento mensile vendite - 2023")
plt.xlabel("Mese")
plt.ylabel("Vendite (migliaia di $)")
plt.legend()
plt.grid(True,linestyle = "--", alpha = 0.6)
plt.show()

plt.figure(figsize = (7,5))
plt.hist(eta_clienti, bins = 8, color = "skyblue", edgecolor = "black", alpha = 0.8)
plt.title("Distribuzione età dei clienti")
plt.xlabel("Età")
plt.ylabel("Frequenza")
plt.show()

plt.figure(figsize = (7,5))
plt.scatter(eta_clienti,spesa_media, color = "red", marker = "o", alpha = 0.7)
plt.title("Relazione tra età e spesa media")
plt.xlabel("Età dei clienti")
plt.ylabel("Spesa media ($)")
plt.grid(True, alpha = 0.6)
plt.show()

fig, ax = plt.subplots(2,2, figsize = (10,8))

ax[0,0].plot(date, vendite, marker = "o", color = "blue")
ax[0,0].set_title("Vendite mensili")

ax[0,1].hist(eta_clienti, bins = 8, color = "orange", edgecolor = "black")
ax[0,1].set_title("Distribuzione età")

ax[1,0].scatter(eta_clienti, spesa_media, alpha = 0.7, color = "green")
ax[1,0].set_title("Età vs Spesa")

ax[1,1].fill_between(date, vendite, alpha = 0.6, color = "lightblue")
ax[1,1].plot(date, vendite, color = "blue")
ax[1,1].set_title("Vendite cumulative")

plt.tight_layout()
plt.show()
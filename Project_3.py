import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

nome = "Mario Rossi"
eta = 34
saldo_conto = 2500.75
vip = True

destinazioni = ["Roma", "Parigi", "Tokyo", "New York", "Il Cairo"]

prezzi_destinazioni = {
    "Roma": 350.0,
    "Parigi": 520.0,
    "Tokyo": 1450.0,
    "New York": 1250.0,
    "Il Cairo": 780.0
}


class Cliente:
    def __init__(self, nome, età, vip):
        self.nome = nome
        self.età = età
        self.vip = vip 
    def __str__(self):
        if self.vip == True:
            return f"Il Cliente si chiama {self.nome}, ha {self.età} anni ed è vip"
        else:
            return f"Il Cliente si chiama {self.nome}, ha {self.età} anni e non è vip"

class Viaggio:
    def __init__(self, destinazione, prezzo, durata):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.durata = durata

class Prenotazione:
    def __init__(self,cliente,viaggio):
        self.cliente = cliente
        self.viaggio = viaggio
        if self.cliente.vip == True:
            self.importo = 0.9*(self.viaggio.prezzo)
        else:
            self.importo = self.viaggio.prezzo
    def dettagli(self):
        print(f"Il Cliente {self.cliente.nome} ha prenotato un viaggio per {self.viaggio.destinazione} ed ha speso {self.importo}")

prezzi_prenotazioni = np.random.randint(200,2000,100)
print(f"Media: {np.mean(prezzi_prenotazioni)}")
print(f"Prezzo min: {np.min(prezzi_prenotazioni)}")
print(f"Prezzo max: {np.max(prezzi_prenotazioni)}")
print(f"Standard Deviation: {np.std(prezzi_prenotazioni)}")
percentuale = np.mean(prezzi_prenotazioni > np.mean(prezzi_prenotazioni)) * 100
print(f"Percentuale sopra la media: {percentuale:.2f}%")

cliente1 = Cliente("Mario Rossi", 34, True)
viaggio1 = Viaggio("Parigi", 500, 5)
pren1 = Prenotazione(cliente1, viaggio1)

print(cliente1)
pren1.dettagli()


lista_nomi = [
    "Mario Rossi",
    "Luca Bianchi",
    "Mario Rossi",
    "Giulia Neri",
    "Paolo Ferrari",
    "Luca Bianchi",
    "Marco Galli",
    "Elena Conti",
    "Luca Bianchi",
    "Chiara Lombardi"
]

lista_destinazioni = [
    "Roma",
    "Parigi",
    "Tokyo",
    "New York",
    "Il Cairo",
    "Roma",
    "Tokyo",
    "Parigi",
    "New York",
    "Il Cairo"
]

lista_prezzi = [350.0, 520.0, 1450.0, 1250.0, 780.0, 400.0, 1500.0, 560.0, 1300.0, 820.0]

lista_giorni_partenza = [
    "2026-04-02",
    "2026-04-05",
    "2026-04-08",
    "2026-04-10",
    "2026-04-12",
    "2026-04-15",
    "2026-04-18",
    "2026-04-20",
    "2026-04-22",
    "2026-04-25"
]

lista_durate = [3, 5, 8, 7, 6, 4, 10, 5, 9, 7]

lista_incassi = [350.0, 520.0, 1450.0, 1250.0, 780.0, 400.0, 1500.0, 560.0, 1300.0, 820.0]

df = pd.DataFrame({
    "Cliente": lista_nomi,
    "Destinazione": lista_destinazioni,
    "Prezzo": lista_prezzi,
    "Giorno_Partenza": lista_giorni_partenza,
    "Durata": lista_durate,
    "Incasso": lista_incassi
})

incasso_totale = df["Incasso"].sum()
print(f"Gli incassi totali sono stati: {incasso_totale} euro")

incasso_medio_per_destinazione = df.groupby("Destinazione")["Incasso"].mean()
top_3_destinazioni = df["Destinazione"].value_counts().head(3)

print("\nIncasso medio per destinazione:")
print(incasso_medio_per_destinazione)

print("\nTop 3 destinazioni più vendute:")
print(top_3_destinazioni)

incasso_per_destinazione = df.groupby("Destinazione")["Incasso"].sum()
incasso_giornaliero = df.groupby("Giorno_Partenza")["Incasso"].sum()
percentuale_vendite = df["Destinazione"].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(incasso_per_destinazione.index, incasso_per_destinazione.values, color="blue")
plt.title("Incasso per ogni destinazione")
plt.xlabel("Destinazione")
plt.ylabel("Incasso totale")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(incasso_giornaliero.index, incasso_giornaliero.values, marker="o", color="red")
plt.title("Andamento giornaliero degli incassi")
plt.xlabel("Giorno di partenza")
plt.ylabel("Incasso")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.pie(percentuale_vendite.values, labels=percentuale_vendite.index, autopct="%1.1f%%", startangle=90)
plt.title("Percentuale di vendite per destinazione")
plt.show()

paese_area = {
    "Roma": "Europa",
    "Parigi": "Europa",
    "Tokyo": "Asia",
    "New York": "America",
    "Il Cairo": "Africa"
}

df["Categoria"] = df["Destinazione"].map(paese_area)

incasso_per_categoria = df.groupby("Categoria")["Incasso"].sum()
durata_media_per_categoria = df.groupby("Categoria")["Durata"].mean()

df.to_csv("prenotazioni_analizzate.csv")

def top_clienti(data,n):
    return data["Cliente"].value_counts().head(n)

print(top_clienti(df,3))

fig, ax = plt.subplots(1,2,figsize=(8,5))
ax[0].bar(df.groupby("Categoria")["Incasso"].mean().index, df.groupby("Categoria")["Incasso"].mean().values, color = "green")
ax[1].plot(df.groupby("Categoria")["Durata"].mean().index, df.groupby("Categoria")["Durata"].mean().values, color = "yellow", marker = "o")
plt.show()

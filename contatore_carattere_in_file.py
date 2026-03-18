
# Legge il file
with open('testo.txt', 'r', encoding='utf-8') as file:
    testo = file.read()

# Inizializza il dizionario per le lettere
conteggio = {}
for lettera in 'abcdefghijklmnopqrstuvwxyz':
    conteggio[lettera] = 0

# Conta le lettere e calcola il totale
totale = 0
for carattere in testo:
    if carattere.isalpha():  # Controlla se è una lettera
        lettera = carattere.lower()  # Converti in minuscolo
        conteggio[lettera] += 1
        totale += 1

# Stampa i risultati
print("Conteggio e frequenza delle lettere:")
for lettera in sorted(conteggio.keys()):
    if conteggio[lettera] > 0:
        percentuale = (conteggio[lettera] / totale) * 100

# Legge il file
with open('testo.txt', 'r', encoding='utf-8') as file:
    testo = file.read()

# Inizializza il dizionario per le lettere
conteggio = {}
for lettera in 'abcdefghijklmnopqrstuvwxyz':
    conteggio[lettera] = 0

# Conta le lettere e calcola il totale
totale = 0
for carattere in testo:
    if carattere.isalpha():  # Controlla se è una lettera
        lettera = carattere.lower()  # Converti in minuscolo
        conteggio[lettera] += 1
        totale += 1

# Stampa i risultati
print("Conteggio e frequenza delle lettere:")
for lettera in sorted(conteggio.keys()):
    if conteggio[lettera] > 0:
        percentuale = (conteggio[lettera] / totale) * 100
        print(f"{lettera}: {conteggio[lettera]} - {percentuale:.2f}%")
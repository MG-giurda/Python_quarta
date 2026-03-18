
ALFABETO = 'abcdefghijklmnopqrstuvwxyz'
def stampa_frequenza(dizionario,alfabeto):
    """
    la funzione stampa le frequenze delle lettere fornite.
    input:
        - dizionario: contiene le freguenze assolute per tutte le lettere
        - alfabeto: stringa che contiene l'alfabeto
    output:
        -none
    """
    for lettera in alfabeto:
        if lettera in dizionario:
            print(f"{lettera}: {dizionario[lettera]}")
def main():
    file = open('testo.txt', 'r', encoding='utf-8')
    testo = file.read()
    file.close()

    conteggio = {}
    totale = 0

    for carattere in testo:
        if carattere.isalpha():
            lettera = carattere.lower()
            if lettera not in conteggio:
                conteggio[lettera] = 0
            conteggio[lettera] += 1
            totale += 1
    stampa_frequenza(conteggio,ALFABETO)
    exit()
    print("Conteggio e frequenza delle lettere:")
    for lettera in ALFABETO:
        if lettera in conteggio:
            percentuale = (conteggio[lettera] / totale) * 100
            print(f"{lettera}: {conteggio[lettera]} - {percentuale:.4f}%")
if __name__ == "__main__":
    main()
ALFABETO = 'abcdefghijklmnopqrstuvwxyz'
def stampa_frequenza(dizionario,alfabeto):
    """
    la funzione stampa le frequenze delle lettere fornite.
    input:
        - dizionario: contiene le freguenze assolute per tutte le lettere
        - alfabeto: stringa che contiene l'alfabeto
    output:
        -none
    """
    for lettera in alfabeto:
        if lettera in dizionario:
            print(f"{lettera}: {dizionario[lettera]}")
def main():
    file = open('testo.txt', 'r', encoding='utf-8')
    testo = file.read()
    file.close()

    conteggio = {}
    totale = 0

    for carattere in testo:
        if carattere.isalpha():
            lettera = carattere.lower()
            if lettera not in conteggio:
                conteggio[lettera] = 0
            conteggio[lettera] += 1
            totale += 1
    stampa_frequenza(conteggio,ALFABETO)
    exit()
    print("Conteggio e frequenza delle lettere:")
    for lettera in ALFABETO:
        if lettera in conteggio:
            percentuale = (conteggio[lettera] / totale) * 100
            print(f"{lettera}: {conteggio[lettera]} - {percentuale:.4f}%")
if __name__ == "__main__":
    main()
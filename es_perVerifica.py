
def main():
    file1 = open("./dati.csv","r",encoding= "utf8")
    righe = file1.readlines()
    file1.close()

    file2 = open("./articolo.txt","r",encoding= "utf8")
    dati = file2.readlines()
    for i in range(len(dati)):
        dati[i] = dati[i].lower()
        dati[i] = dati[i].split(" ")
    aperturafile(dati)
    file2.close()
    




    giocatori = [
    {"nome": "Player1", "punteggio": 4500},
    {"nome": "Player2", "punteggio": 7200},
    {"nome": "Player3", "punteggio": 3100},
    {"nome": "Player4", "punteggio": 8900},
    {"nome": "Player5", "punteggio": 5600}
]
    n = giocatoreMaggiore(giocatori)
    print(n)

def aperturafile(articolo):
    parole = []

    for riga in articolo:          # ogni riga
        for parola in riga:        # ogni parola della riga
            parola = parola.strip()
            if parola != "":
                parole.append(parola)

    max_cont = 0
    parola_frequente = ""

    for p in parole:
        cont = 0
        for x in parole:
            if p == x:
                cont += 1

        if cont > max_cont:
            max_cont = cont
            parola_frequente = p

    print("Parola più frequente:", parola_frequente)

def giocatoreMaggiore(giocatori):
    lista = []
    max_punteggio = giocatori[0]["punteggio"]
    nome_max = giocatori[0]["nome"]

    for g in giocatori:
        if g["punteggio"] > max_punteggio:
            max_punteggio = g["punteggio"]
            nome_max = g["nome"]
    lista.append(nome_max)
    lista.append(max_punteggio)
    return lista

if __name__ == "__main__":
    main()

def main():
    file1 = open("./dati.csv","r",encoding= "utf8")
    righe = file1.readlines()
    file1.close()

    file2 = open("./articolo.txt","r",encoding= "utf8")
    dati = file2.readlines()
    for i in range(len(dati)):
        dati[i] = dati[i].lower()
        dati[i] = dati[i].split(" ")
    aperturafile(dati)
    file2.close()
    




    giocatori = [
    {"nome": "Player1", "punteggio": 4500},
    {"nome": "Player2", "punteggio": 7200},
    {"nome": "Player3", "punteggio": 3100},
    {"nome": "Player4", "punteggio": 8900},
    {"nome": "Player5", "punteggio": 5600}
]
    n = giocatoreMaggiore(giocatori)
    print(n)

def aperturafile(articolo):
    parole = []

    for riga in articolo:          # ogni riga
        for parola in riga:        # ogni parola della riga
            parola = parola.strip()
            if parola != "":
                parole.append(parola)

    max_cont = 0
    parola_frequente = ""

    for p in parole:
        cont = 0
        for x in parole:
            if p == x:
                cont += 1

        if cont > max_cont:
            max_cont = cont
            parola_frequente = p

    print("Parola più frequente:", parola_frequente)

def giocatoreMaggiore(giocatori):
    lista = []
    max_punteggio = giocatori[0]["punteggio"]
    nome_max = giocatori[0]["nome"]

    for g in giocatori:
        if g["punteggio"] > max_punteggio:
            max_punteggio = g["punteggio"]
            nome_max = g["nome"]
    lista.append(nome_max)
    lista.append(max_punteggio)
    return lista

if __name__ == "__main__":
    main()
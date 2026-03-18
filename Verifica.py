
def main():
    dati = [
    {"citta":"Milano", "temp":12},
    {"citta":"Roma","temp":18},
    {"citta":"Milano", "temp":14},
    {"citta":"Napoli","temp":20},
    {"citta":"Roma","temp":17},
    {"citta":"Napoli","temp":22},
    {"citta":"Milano", "temp":10},
    ]
    tempM= temp_media(dati)
    print("la media di tutte le rilevazioni è:")
    print(tempM)



    n =filtra_citta(dati,'Milano')
    print(n)

    l = []
    l= temp_per_cittta(dati)
    print(l)



def temp_media(dati):
    somma = 0
    media = 0
    for i in dati:
        somma += i["temp"]
        media = somma / len(dati)
    return media
def filtra_citta(dati,nome):
    temperatura = []
    for i in dati:
        if nome in i["citta"]:
           temperatura.append(nome["temp"])
    return temperatura
def temp_per_cittta(dati):
    diz ={}
    lista = []
    for i in dati:
        citta = i["citta"]
        temp = i["temp"]
        if i["citta"] in diz:
            diz[citta].append(temp)
        else:
             diz[citta] = [temp]
    return diz










if __name__ == "__main__":
    main()
def main():
    dati = [
    {"citta":"Milano", "temp":12},
    {"citta":"Roma","temp":18},
    {"citta":"Milano", "temp":14},
    {"citta":"Napoli","temp":20},
    {"citta":"Roma","temp":17},
    {"citta":"Napoli","temp":22},
    {"citta":"Milano", "temp":10},
    ]
    tempM= temp_media(dati)
    print("la media di tutte le rilevazioni è:")
    print(tempM)



    n =filtra_citta(dati,'Milano')
    print(n)

    l = []
    l= temp_per_cittta(dati)
    print(l)



def temp_media(dati):
    somma = 0
    media = 0
    for i in dati:
        somma += i["temp"]
        media = somma / len(dati)
    return media
def filtra_citta(dati,nome):
    temperatura = []
    for i in dati:
        if nome in i["citta"]:
           temperatura.append(nome["temp"])
    return temperatura
def temp_per_cittta(dati):
    diz ={}
    lista = []
    for i in dati:
        citta = i["citta"]
        temp = i["temp"]
        if i["citta"] in diz:
            diz[citta].append(temp)
        else:
             diz[citta] = [temp]
    return diz










if __name__ == "__main__":
    main()
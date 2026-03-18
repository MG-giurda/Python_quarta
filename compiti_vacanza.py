# pari e dispari 

def pari_dispari(numeri):
    pari = []
    dispari = []
    
    for n in numeri:
        if n % 2 == 0:
            pari.append(n)
        else:
            dispari.append(n)
    
    return pari, dispari

numeri = [3, 8, 12, 7, 2, 15, 20, 9, 4]
pari, dispari = pari_dispari(numeri)

print("Pari:", pari)
print("Dispari:", dispari)

# voto più freguente

studenti_voti = {
    "Marco": 7,
    "Sara": 8,
    "Luca": 6,
    "Elena": 8,
    "Paolo": 7,
    "Giulia": 8,
    "Andrea": 6,
    "Chiara": 7
}

frequenza = {}

for voto in studenti_voti.values():
    if voto in frequenza:
        frequenza[voto] += 1
    else:
        frequenza[voto] = 1

voto_piu_frequente = None
max_frequenza = 0

for voto in frequenza:
    if frequenza[voto] > max_frequenza:
        max_frequenza = frequenza[voto]
        voto_piu_frequente = voto

print("Voto più frequente:", voto_piu_frequente)


# classifica giocatori

def classifica_giocatori(giocatori):
    for i in range(len(giocatori)):
        for j in range(i + 1, len(giocatori)):
            if giocatori[j]["punteggio"] > giocatori[i]["punteggio"]:
                giocatori[i], giocatori[j] = giocatori[j], giocatori[i]

    for i in range(len(giocatori)):
        print(i + 1, giocatori[i]["nome"], "-", giocatori[i]["punteggio"])


giocatori = [
    {"nome": "Player1", "punteggio": 4500},
    {"nome": "Player2", "punteggio": 7200},
    {"nome": "Player3", "punteggio": 3100},
    {"nome": "Player4", "punteggio": 8900},
    {"nome": "Player5", "punteggio": 5600}
]

classifica_giocatori(giocatori)

# nuemeri comuni 

def main():
    lista_a = [5,6,7,8,9]
    lista_b = [1,2,3,4,5,6]
    new_list1 = elementic(lista_a,lista_b)
    new_list2 = elementic2(lista_a,lista_b)
    list_max = secondomassimo(lista_a)
    print(new_list1)
    print(new_list2)
    print(list_max)

def elementic(lista_a,lista_b):
    new_list = []
    for a in lista_a:
        for b in lista_b:
            if b == a:
                new_list.append(b)
    return new_list

def elementic2(lista_a,lista_b):
    new_list = []
    for a in lista_a:
        if a in lista_b:
            new_list.append(a)
    return new_list

def secondomassimo(lista_a):

    massimo = lista_a[0]
    for v in lista_a:
        if v > massimo:
            massimo = v

    lista_a.remove(massimo)

    secondo = lista_a[0]
    for v in lista_a:
        if v > secondo:
            secondo = v
    return secondo

if __name__ == "__main__":
    main()

# pari e dispari 

def pari_dispari(numeri):
    pari = []
    dispari = []
    
    for n in numeri:
        if n % 2 == 0:
            pari.append(n)
        else:
            dispari.append(n)
    
    return pari, dispari

numeri = [3, 8, 12, 7, 2, 15, 20, 9, 4]
pari, dispari = pari_dispari(numeri)

print("Pari:", pari)
print("Dispari:", dispari)

# voto più freguente

studenti_voti = {
    "Marco": 7,
    "Sara": 8,
    "Luca": 6,
    "Elena": 8,
    "Paolo": 7,
    "Giulia": 8,
    "Andrea": 6,
    "Chiara": 7
}

frequenza = {}

for voto in studenti_voti.values():
    if voto in frequenza:
        frequenza[voto] += 1
    else:
        frequenza[voto] = 1

voto_piu_frequente = None
max_frequenza = 0

for voto in frequenza:
    if frequenza[voto] > max_frequenza:
        max_frequenza = frequenza[voto]
        voto_piu_frequente = voto

print("Voto più frequente:", voto_piu_frequente)


# classifica giocatori

def classifica_giocatori(giocatori):
    for i in range(len(giocatori)):
        for j in range(i + 1, len(giocatori)):
            if giocatori[j]["punteggio"] > giocatori[i]["punteggio"]:
                giocatori[i], giocatori[j] = giocatori[j], giocatori[i]

    for i in range(len(giocatori)):
        print(i + 1, giocatori[i]["nome"], "-", giocatori[i]["punteggio"])


giocatori = [
    {"nome": "Player1", "punteggio": 4500},
    {"nome": "Player2", "punteggio": 7200},
    {"nome": "Player3", "punteggio": 3100},
    {"nome": "Player4", "punteggio": 8900},
    {"nome": "Player5", "punteggio": 5600}
]

classifica_giocatori(giocatori)

# nuemeri comuni 

def main():
    lista_a = [5,6,7,8,9]
    lista_b = [1,2,3,4,5,6]
    new_list1 = elementic(lista_a,lista_b)
    new_list2 = elementic2(lista_a,lista_b)
    list_max = secondomassimo(lista_a)
    print(new_list1)
    print(new_list2)
    print(list_max)

def elementic(lista_a,lista_b):
    new_list = []
    for a in lista_a:
        for b in lista_b:
            if b == a:
                new_list.append(b)
    return new_list

def elementic2(lista_a,lista_b):
    new_list = []
    for a in lista_a:
        if a in lista_b:
            new_list.append(a)
    return new_list

def secondomassimo(lista_a):

    massimo = lista_a[0]
    for v in lista_a:
        if v > massimo:
            massimo = v

    lista_a.remove(massimo)

    secondo = lista_a[0]
    for v in lista_a:
        if v > secondo:
            secondo = v
    return secondo

if __name__ == "__main__":
    main()


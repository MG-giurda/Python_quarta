
def main():
    file = open("./dati.csv","r",encoding= "utf8")
    righe = file.readlines()
    file.close()
    lista_nomi = ["luca","Mario","alice"]
    lista_voti = [8,9,7]
    lista = {}
    for n,v in zip(lista_nomi,lista_voti):
        lista[n] = v
    print(f'il voto di luca è: {lista["luca"]}')

19,208,7,1
def main1():
    voti = {"ak": 7, "rob": 8, "durso": 6}

    nome_max = ""
    max = 0   

    for nome in voti:
        if voti[nome] > max:
            max = voti[nome]
            nome_max = nome

    print("Lo studente con il voto più alto è:", nome_max)


if __name__ == "__name__":
    main()
def main():
    file = open("./dati.csv","r",encoding= "utf8")
    righe = file.readlines()
    file.close()
    lista_nomi = ["luca","Mario","alice"]
    lista_voti = [8,9,7]
    lista = {}
    for n,v in zip(lista_nomi,lista_voti):
        lista[n] = v
    print(f'il voto di luca è: {lista["luca"]}')

19,208,7,1
def main1():
    voti = {"ak": 7, "rob": 8, "durso": 6}

    nome_max = ""
    max = 0   

    for nome in voti:
        if voti[nome] > max:
            max = voti[nome]
            nome_max = nome

    print("Lo studente con il voto più alto è:", nome_max)


if __name__ == "__name__":

    main1()
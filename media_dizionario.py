
def leggi_registro(nome_file):
    """Restituisce una lista di righe del file."""
    with open(nome_file, "r", encoding="utf-8") as file:
        righe = file.readlines()
    return righe


def calcola_media(voti_tot):
    """Restituisce la media di una lista di voti."""
    voti = [float(v) for v in voti_tot]
    return sum(voti) / len(voti)


def classifica(nome, voti):
    """
    Restituisce una lista: [nome, voti_ordinati]
    """
    voti_ordinati = sorted([float(v) for v in voti])
    return [nome, voti_ordinati]


def stampa_podio(lista_medie):
    """
    Stampa i primi 3 della classifica (ordinati per media).
    lista_medie = [(nome, media), (...)]
    """
    lista_medie.sort( reverse=True)

    print("\n PODIO STUDENTI:")
    for i, (nome, media) in enumerate(lista_medie[:3], start=1):
        print(f"{i}) {nome} - media {media:.2f}")
    print()


def trova_insufficienti(media):
    """Restituisce True se la media è insufficiente."""
    return media < 6


def main():
    righe = leggi_registro("registro.txt")

    lista_medie = []  

    for riga in righe:
        campi = riga.strip().split(";")
        nome = campi[0]
        voti = campi[1:]

    
        media = calcola_media(voti)
        print(f"{nome}  media: {media:.2f}")

        lista_medie.append((nome, media))

        if trova_insufficienti(media):
            print(f" {nome} è insufficiente\n")
        else:
            print(" Media sufficiente\n")

        
        ordine = classifica(nome, voti)
        print("Voti ordinati:", ordine, "\n")


    stampa_podio(lista_medie)


if __name__ == "__main__":
    main()

def leggi_registro(nome_file):
    """Restituisce una lista di righe del file."""
    with open(nome_file, "r", encoding="utf-8") as file:
        righe = file.readlines()
    return righe


def calcola_media(voti_tot):
    """Restituisce la media di una lista di voti."""
    voti = [float(v) for v in voti_tot]
    return sum(voti) / len(voti)


def classifica(nome, voti):
    """
    Restituisce una lista: [nome, voti_ordinati]
    """
    voti_ordinati = sorted([float(v) for v in voti])
    return [nome, voti_ordinati]


def stampa_podio(lista_medie):
    """
    Stampa i primi 3 della classifica (ordinati per media).
    lista_medie = [(nome, media), (...)]
    """
    lista_medie.sort( reverse=True)

    print("\n PODIO STUDENTI:")
    for i, (nome, media) in enumerate(lista_medie[:3], start=1):
        print(f"{i}) {nome} - media {media:.2f}")
    print()


def trova_insufficienti(media):
    """Restituisce True se la media è insufficiente."""
    return media < 6


def main():
    righe = leggi_registro("registro.txt")

    lista_medie = []  

    for riga in righe:
        campi = riga.strip().split(";")
        nome = campi[0]
        voti = campi[1:]

    
        media = calcola_media(voti)
        print(f"{nome}  media: {media:.2f}")

        lista_medie.append((nome, media))

        if trova_insufficienti(media):
            print(f" {nome} è insufficiente\n")
        else:
            print(" Media sufficiente\n")

        
        ordine = classifica(nome, voti)
        print("Voti ordinati:", ordine, "\n")


    stampa_podio(lista_medie)


if __name__ == "__main__":
    main()


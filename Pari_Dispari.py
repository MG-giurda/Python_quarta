
# pari e dispari 

# simulare il gioco pari dispari
# -n numero di partite 
# - nome primo giocatore
# - nome secondo giocatore 

# simulare :
# esempio caso n= 3
# 1) d = {"nome giocatore1":[3,8,1],"nome giocatore2":[1,5,4]}
# le singole partite giocatore sono generate con random

# 2) creare una lista che contiene i vincitori per ogni partita

# ipotesi il primo giocatore vince se esce pari

import random

def genera(n, nome1, nome2):
    lista_vincitori = []
    d = {nome1: [], nome2: []} 
    
    for i in range(n):
        n1 = random.randint(0, 5)
        n2 = random.randint(0, 5)
        
            
        d[nome1].append(n1)
        d[nome2].append(n2) 
        

        print(f"Turno {i + 1}: ")
        print(nome1, ": ", n1)
        print(nome2, ": ", n2)
        
        if (n1 + n2) % 2 == 0:
            print(nome1, "è il vincitore\n")
            lista_vincitori.append(nome1)
        else:
            print(nome2, "è il vincitore\n")
            lista_vincitori.append(nome2)
    
    print("\nRisultati finali:")
    print(d)
    return lista_vincitori

def main():
    giocatore1 = input("Inserisci il nome del primo giocatore: ")
    giocatore2 = input("Inserisci il nome del secondo giocatore: ")
    turni = int(input("Inserisci quante partite vuoi fare: "))
    
    vincitori = genera(turni, giocatore1, giocatore2)
    
    print("\nLista vincitori: ")
    print(vincitori)

if __name__ == "__main__":
    main()

# pari e dispari 

# simulare il gioco pari dispari
# -n numero di partite 
# - nome primo giocatore
# - nome secondo giocatore 

# simulare :
# esempio caso n= 3
# 1) d = {"nome giocatore1":[3,8,1],"nome giocatore2":[1,5,4]}
# le singole partite giocatore sono generate con random

# 2) creare una lista che contiene i vincitori per ogni partita

# ipotesi il primo giocatore vince se esce pari

import random

def genera(n, nome1, nome2):
    lista_vincitori = []
    d = {nome1: [], nome2: []} 
    
    for i in range(n):
        n1 = random.randint(0, 5)
        n2 = random.randint(0, 5)
        
            
        d[nome1].append(n1)
        d[nome2].append(n2) 
        

        print(f"Turno {i + 1}: ")
        print(nome1, ": ", n1)
        print(nome2, ": ", n2)
        
        if (n1 + n2) % 2 == 0:
            print(nome1, "è il vincitore\n")
            lista_vincitori.append(nome1)
        else:
            print(nome2, "è il vincitore\n")
            lista_vincitori.append(nome2)
    
    print("\nRisultati finali:")
    print(d)
    return lista_vincitori

def main():
    giocatore1 = input("Inserisci il nome del primo giocatore: ")
    giocatore2 = input("Inserisci il nome del secondo giocatore: ")
    turni = int(input("Inserisci quante partite vuoi fare: "))
    
    vincitori = genera(turni, giocatore1, giocatore2)
    
    print("\nLista vincitori: ")
    print(vincitori)

if __name__ == "__main__":
    main()


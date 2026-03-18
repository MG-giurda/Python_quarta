# social network --> rete di utenti 
class Rete():
    def __init__(self):
        self.utenti = []
    def iscirivi_utente(self,utente): # utente è oggetto di tipo utente 
        self.utenti.append(utente) 
    def __str__(self):
        return f"N° utenti: {len(self.utenti)}"
    def aggiungi_amicizia(self,utente1,utente2):
        #crea amcizia tra utente1 e utente2
        if (utente1 in self.utenti) and (utente2 in self.utenti):
            utente1.aggiungi_amico(utente2)
            utente2.aggiungi_amico(utente1)
        else:
            print("errore almeno uno dei 2 non è iscritto")
            
    def amici_in_comune(self,utente1,utente2):
        #restituisce la lista degli amici in comune tra utente1 e utente2 
        #si tratta di una lista di utente!
        lista_comune = []
        for nome in utente1.amici:
            if nome in utente2.amici:
                lista_comune.append(nome)
        return lista_comune
    def suggerisci_amici(self,utente):
        #fammi il suggerisci amici 
        suggeriti = []
        for amico in utente.amici:
            for amico_di_amico in amico.amici:
                if amico_di_amico not in utente.amici and amico_di_amico != utente:
                    suggeriti.append(amico_di_amico)
        return suggeriti
        
class Utente():
    def __init__(self,nome):
        self.nome = nome 
        self.amici = []  # lista di altri utenti 
    def aggiungi_amico(self,utente):
        self.amici.append(utente)
    def __str__(self):
        #stampa l'utente e i suoi contatti cioè gli amici 
        lista_nomi = [amico.nome for amico in self.amici]
        return f"{self.nome}: {lista_nomi}"

def main ():
    social_network = Rete() # rete vuota 
    
    luca = Utente("luca")
    mario = Utente("mario")
    lucia = Utente("lucia")
    mateo = Utente("matteo")

    social_network.iscirivi_utente(luca)
    social_network.iscirivi_utente(mario)
    social_network.iscirivi_utente(lucia)

    social_network.aggiungi_amicizia(mario,luca)
    social_network.aggiungi_amicizia(mario,lucia)
    social_network.aggiungi_amicizia(luca,lucia)
    social_network.aggiungi_amicizia(mario,mateo)
    

    comune = social_network.amici_in_comune(mario,luca)
    sugerisci = social_network.suggerisci_amici(luca)

    print(social_network)
    print(mario)
    print(comune)
    print(sugerisci)


if __name__ == "__main__":
    main()

# aggiunta 
# metodo per aggiungere utenti da file 
# file 
# Alice: Mario, Claudia,luca
# Claudia: Alice,Luca
# Giorgio:
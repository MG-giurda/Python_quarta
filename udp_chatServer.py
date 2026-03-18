

import socket

IP_PORTA = ("localhost",12000)
SEPARATORE = "|"
LOG_LEVEL = "DEBUG"


BUFFER_SIZE = (4096)

def log(stringa,tipo):
    """
    stringa = stringa stampata in output
    tip = INFO,DEBUG o ERROR

    """
    if (tipo.upper() == "DEBUG") and (LOG_LEVEL == "DEBUG"):
        print(f"[DEBUG]: {stringa}")
    elif(tipo.upper() == "INFO"):
        print(f"[INFO]: {stringa}")
    elif(tipo.upper() == "ERROR"):
        print(f"[ERROR]: {stringa}")

def main():

    # rubrica utenti usiamo un dizionario
    rubrica = {}

    s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)   # primo nome è librera il secondo è la classe 

    #lego scket
    s.bind(IP_PORTA)

    #print("Server attivo")
    log("Server attivo","debug")

    while True:
        dati,ip_port_mittente = s.recvfrom(BUFFER_SIZE)
        campi = dati.decode().split(SEPARATORE)
        print(f"ricevuto {campi[1]} da {campi[0]}")


        if campi[0].upper() == "HELLO" and len(campi) == 2:
            nickname = campi[1]
            rubrica[nickname] = ip_port_mittente
            print(f"Registrato: {nickname} -> {ip_port_mittente}")

        
        elif len(campi) == 2:
            destinatario = campi[0]
            messaggio = campi[1]
            if destinatario in rubrica:
                s.sendto(messaggio.encode(), rubrica[destinatario])
                print(f"Inoltrato a {destinatario}")
            else:
                #print(f"Destinatario {destinatario} non trovato in rubrica")
                log("Destinatario {destinatario} non trovato in rubrica","ERRORE")

        if dati.decode().upper() == "EXIT":
            break

    #CHIUDE  IL SOCKET 
    s.close()


if __name__ == "__main__":
    main()
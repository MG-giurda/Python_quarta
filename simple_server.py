# PROCESSO SERVER: colui che eroga servizi per esempio di comunicazione 

import socket

def main():
    #1) CREAZIONE DEL SOCKET 
    # UN SOCKET è UN ENDPOINT DI COMUNICAZIONE (esempio: cornetta telefonica)
    #                   IPV4            UDP
    s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)   # primo nome è librera il secondo è la classe 

    #2)SOLO SUL SERVER (DI SOLITO) LEGARE IL SOCKET A INIDIZZO IP+PORTA 
    # LA PORTA è UN NUMERO A (16 BIT) CHE INIDIRIZZA UN PROCESSO NEL COMPUTER
    # LE PORTE < 1024 SI CHIMANO WELL-KNOWN (NON USARE)
    IP_PORTA = ("127.0.0.1",9600)
    s.bind(IP_PORTA)

    # ORA IL SOCKET PUò ESSERE USATO PER COMUNICARE 
    BUFFER_SIZE = 4096
    print("SERVER IN ASCOLTO")
    while True:
        # i dati sono strighe binarie
        dati,ip_porta_mittente =s.recvfrom(BUFFER_SIZE) # ISTRUZIONE BLOCCANTE !!!!!
        stringa = dati.decode() # 
        print(f"Ho ricevuta {stringa} che ha usato {ip_porta_mittente}")
        if stringa.upper() == "EXIT":
            break

    #CHIUDE  IL SOCKET 
    s.close()


if __name__ == "__main__":
    main()
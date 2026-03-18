# PROCESSO CLIENT: colui che eroga servizi per esempio di comunicazione 

import socket

def main():
    #1) CREAZIONE DEL SOCKET 
    # UN SOCKET è UN ENDPOINT DI COMUNICAZIONE (esempio: cornetta telefonica)
    #                   IPV4            UDP
    s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)   # primo nome è librera il secondo è la classe 

    DESTINATARIO = ("127.0.0.1",9600) 
    messaggio = input("-> ")
    s.sendto(messaggio.encode(),DESTINATARIO)

    #CHIUDE  IL SOCKET 
    s.close()


if __name__ == "__main__":
    main()
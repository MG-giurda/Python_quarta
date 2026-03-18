import socket

SERVER_CHAT = ("localhost", 12000)#192.168.68.127
NICKNAME = "ferreri"
SEPARATORE = "|"

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", 0))

    # Registrazione al server
    s.sendto(f"HELLO{SEPARATORE}{NICKNAME}".encode(), SERVER_CHAT)
    print(f"Connesso al server come '{NICKNAME}'")

    while True:
        scelta = input("\nMESSAGGIO o EXIT -> ").strip()

        if scelta.upper() == "EXIT":
            s.sendto("EXIT".encode(), SERVER_CHAT)
            break

        elif scelta.upper() == "MESSAGGIO":
            messaggio = input("DESTINATARIO|MESSAGGIO -> ").strip()
            campi = messaggio.split(SEPARATORE)

            if len(campi) == 2:
                destinatario, mess = campi
                s.sendto(f"{destinatario.strip()}{SEPARATORE}{mess.strip()}".encode(), SERVER_CHAT)
            else:
                print("ERRORE: usa il formato  destinatario|messaggio")

        else:
            print("Comando non valido. Scrivi MESSAGGIO o EXIT")

    s.close()

if __name__ == "__main__":
    main()
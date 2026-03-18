import socket

def main():
    while True:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(5)

        DESTINATARIO = ("192.168.68.127", 9600)
        messaggio = input("-> ")
        s.sendto(messaggio.encode(), DESTINATARIO)

        if messaggio.upper() == "QUIT":
            s.close()
            break

        try:
            output, _ = s.recvfrom(65535)
            print(output.decode(errors="replace"))
        except socket.timeout:
            print("Nessuna risposta dal server")

        s.close()

if __name__ == "__main__":
    main()
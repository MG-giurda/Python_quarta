
# classe ip adress init(self,ip,subnet_mask)
# la subnet viene passata attraverso la versione cdr /24 
# funzione network (self) restituisce l'indirizzo di rete 
# funzione broadcastAdress(self) restituisce l'indirizzo di broadcast
# funzione hostnumber ( self ) restituisce il numero di host 
class IPAddress:
    def __init__(self, ip, subnet):
        self.ip = ip
        self.subnet = subnet

    def network(self):
        parti = self.ip.split(".")
        parti[3] = "0"
        return parti[0] + "." + parti[1] + "." + parti[2] + "." + parti[3]

    def broadcastAddress(self):
        parti = self.ip.split(".")
        parti[3] = "255"
        return parti[0] + "." + parti[1] + "." + parti[2] + "." + parti[3]

    def hostnumber(self):
        return 254


def main():
    ip = IPAddress("192.168.1.10", 24)

    print("Network:", ip.network())
    print("Broadcast:", ip.broadcastAddress())
    print("Numero host:", ip.hostnumber())


if __name__ == "__main__":
    main()




# classe ip adress init(self,ip,subnet_mask)
# la subnet viene passata attraverso la versione cdr /24 
# funzione network (self) restituisce l'indirizzo di rete 
# funzione broadcastAdress(self) restituisce l'indirizzo di broadcast
# funzione hostnumber ( self ) restituisce il numero di host 
class IPAddress:
    def __init__(self, ip, subnet):
        self.ip = ip
        self.subnet = subnet

    def network(self):
        parti = self.ip.split(".")
        parti[3] = "0"
        return parti[0] + "." + parti[1] + "." + parti[2] + "." + parti[3]

    def broadcastAddress(self):
        parti = self.ip.split(".")
        parti[3] = "255"
        return parti[0] + "." + parti[1] + "." + parti[2] + "." + parti[3]

    def hostnumber(self):
        return 254


def main():
    ip = IPAddress("192.168.1.10", 24)

    print("Network:", ip.network())
    print("Broadcast:", ip.broadcastAddress())
    print("Numero host:", ip.hostnumber())


if __name__ == "__main__":
    main()




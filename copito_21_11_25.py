
def main():
    file = open("./macvendors.csv", "r", encoding="utf-8")
    righe = file.readlines()
    file.close()

    elenco = {}

    mac_address = []
    vendor = []

    for riga in righe[1:]:  
        campi = riga.split(",")
        mac_address.append(campi[0])  
        vendor.append(campi[1]) 
    
    for mac, vend in zip(mac_address, vendor):
        chiave = mac.upper()  
        valore = vend
        elenco[chiave] = valore

    ricerca = "70:B3:D5:19:B"
  
    if ricerca in elenco:
        print("Vendor: ", elenco[ricerca])
    else:
        print("Vendor non trovato")

if __name__ == "__main__":
    main()
def main():
    file = open("./macvendors.csv", "r", encoding="utf-8")
    righe = file.readlines()
    file.close()

    elenco = {}

    mac_address = []
    vendor = []

    for riga in righe[1:]:  
        campi = riga.split(",")
        mac_address.append(campi[0])  
        vendor.append(campi[1]) 
    
    for mac, vend in zip(mac_address, vendor):
        chiave = mac.upper()  
        valore = vend
        elenco[chiave] = valore

    ricerca = "70:B3:D5:19:B"
  
    if ricerca in elenco:
        print("Vendor: ", elenco[ricerca])
    else:
        print("Vendor non trovato")

if __name__ == "__main__":
    main()
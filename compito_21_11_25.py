
import uuid

def getMyMac():
    mac = uuid.getnode()
    mac_str = ":".join(f"{(mac>>i)&0xff:02x}"for i in range(40,-1,-8))
    return mac_str

def preparaMac(mac_str):
    mac_str = mac_str.replace("-",":")
    return mac_str.upper()
     

def main():
    file = open("./mac-vendors-export.csv", "r", encoding="utf-8")
    righe = file.readlines()[1:]
    file.close()
    elencoMacVendor= {}
    for riga in righe:
        elem = riga.split(",")
        elencoMacVendor[elem[0]] = elem[1]
    print(elencoMacVendor["70:B3:D5:19:B"])
    myMac= getMyMac()
    #print(elencoMacVendor[]) # quesyo key non esiste nel dizionario
    myMacPreparato = preparaMac(myMac)
    primitreByte= myMacPreparato[:8]
    if(primitreByte in elencoMacVendor):
        print(f"il produttore del dispositivo con mac adress {myMacPreparato} è {elencoMacVendor[primitreByte]}")
    else:
        print(f"il produttore del dispositivo con mac adress {myMacPreparato} è ignoto")


if __name__ == "__main__":
    main()
import uuid

def getMyMac():
    mac = uuid.getnode()
    mac_str = ":".join(f"{(mac>>i)&0xff:02x}"for i in range(40,-1,-8))
    return mac_str

def preparaMac(mac_str):
    mac_str = mac_str.replace("-",":")
    return mac_str.upper()
     

def main():
    file = open("./mac-vendors-export.csv", "r", encoding="utf-8")
    righe = file.readlines()[1:]
    file.close()
    elencoMacVendor= {}
    for riga in righe:
        elem = riga.split(",")
        elencoMacVendor[elem[0]] = elem[1]
    print(elencoMacVendor["70:B3:D5:19:B"])
    myMac= getMyMac()
    #print(elencoMacVendor[]) # quesyo key non esiste nel dizionario
    myMacPreparato = preparaMac(myMac)
    primitreByte= myMacPreparato[:8]
    if(primitreByte in elencoMacVendor):
        print(f"il produttore del dispositivo con mac adress {myMacPreparato} è {elencoMacVendor[primitreByte]}")
    else:
        print(f"il produttore del dispositivo con mac adress {myMacPreparato} è ignoto")


if __name__ == "__main__":

    main()
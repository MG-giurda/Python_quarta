


presenze = {
    "Marco": ["2024-01-10", "2024-01-11", "2024-01-12", "2024-01-15"],
    "Sara": ["2024-01-10", "2024-01-12", "2024-01-15", "2024-01-16", ],
    "Luca": ["2024-01-10", "2024-01-11"],
    "Elena": ["2024-01-10", "2024-01-11", "2024-01-12", "2024-01-15", "2024-01-16"]
}


def conta_presenze(registro, nome_studente):
    if nome_studente in registro:
        return len(registro[nome_studente])
    return 0


def studente_piu_presente(registro):
    max_presenze = -1
    studente_top = None
    
    for nome in registro:
        if len(registro[nome]) > max_presenze:
            max_presenze = len(registro[nome])
            studente_top = nome
    return studente_top

def presenti_in_data(registro, data):
    lista_presenti = []
    for nome in registro:
        if data in registro[nome]:
            lista_presenti.append(nome)
    return lista_presenti


print(f"Presenze di Marco: {conta_presenze(presenze, 'Marco')}")
print(f"Studente con più presenze: {studente_piu_presente(presenze)}")
print(f"Presenti il 2024-01-11: {presenti_in_data(presenze, '2024-01-11')}")


presenze = {
    "Marco": ["2024-01-10", "2024-01-11", "2024-01-12", "2024-01-15"],
    "Sara": ["2024-01-10", "2024-01-12", "2024-01-15", "2024-01-16", ],
    "Luca": ["2024-01-10", "2024-01-11"],
    "Elena": ["2024-01-10", "2024-01-11", "2024-01-12", "2024-01-15", "2024-01-16"]
}


def conta_presenze(registro, nome_studente):
    if nome_studente in registro:
        return len(registro[nome_studente])
    return 0


def studente_piu_presente(registro):
    max_presenze = -1
    studente_top = None
    
    for nome in registro:
        if len(registro[nome]) > max_presenze:
            max_presenze = len(registro[nome])
            studente_top = nome
    return studente_top

def presenti_in_data(registro, data):
    lista_presenti = []
    for nome in registro:
        if data in registro[nome]:
            lista_presenti.append(nome)
    return lista_presenti


print(f"Presenze di Marco: {conta_presenze(presenze, 'Marco')}")
print(f"Studente con più presenze: {studente_piu_presente(presenze)}")
print(f"Presenti il 2024-01-11: {presenti_in_data(presenze, '2024-01-11')}")


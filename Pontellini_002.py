import re
import random

#Lista di studenti (nome + cognome)
studenti_ordinati = [
    "Marco Arlotti",
    "Angelo Berlini",
    "Luca Bernardini",
    "Alberto Bruscolini",
    "Marco Clementi",
    "Francesco Cervesi",
    "Alessandro del Baldo",
    "Romeo d'Angelo Sante",
    "Ibragimov Kamil",
    "Simon Kola",
    "Amin Kriouech",
    "Matteo Massa",
    "Cristian Monticelli",
    "Eldar Nedria",
    "Lorenzo Pezzolesi",
    "Luca Pontellini",
    "Nicolò Romagna",
    "Alessandro Sanchi",
    "Luca Santini",
    "Diego Torsani"
]

#Filtro atomo
def filtra_atomo(input_string):
    pattern = re.compile(re.escape(input_string), re.IGNORECASE)
    filtrati = []
    for studente in studenti_ordinati:
        if pattern.search(studente):
            filtrati.append(studente)
    return filtrati

#Filtro gruppo
def filtra_gruppo(input_string):
    gruppo_regex = ""
    for char in input_string:
        gruppo_regex += re.escape(char) + ".*"
    if gruppo_regex.endswith(".*"):
        gruppo_regex = gruppo_regex[:-2]

    pattern = re.compile(gruppo_regex, re.IGNORECASE)
    filtrati = []
    for studente in studenti_ordinati:
        if pattern.search(studente):
            filtrati.append(studente)
    return filtrati

#Filtro range
def filtra_range(input_string):
    min_char = min(input_string)
    max_char = max(input_string)
    pattern = re.compile(f'[{re.escape(min_char)}-{re.escape(max_char)} ]+', re.IGNORECASE)
    filtrati = []
    for studente in studenti_ordinati:
        if pattern.search(studente):
            filtrati.append(studente)
    return filtrati

#Funzione principale
def estrai_nominativi(input_string):
    filtrati = filtra_atomo(input_string)
    if filtrati:
        return random.sample(filtrati, min(3, len(filtrati)))

    filtrati = filtra_gruppo(input_string)
    if filtrati:
        return random.sample(filtrati, min(3, len(filtrati)))

    filtrati = filtra_range(input_string)
    return random.sample(filtrati, min(3, len(filtrati)))
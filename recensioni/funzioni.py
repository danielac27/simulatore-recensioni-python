import json

def login (utenti):

    print("=== BENVENUTO ===")

    while True:
        nome_utente = input("Inserisci il tuo nome utente per accedere: ").strip().lower()

        if nome_utente in utenti:
            password_corretta = utenti[nome_utente]

            while True:
                prova_password = input("Inserisci la tua password: ")
                if prova_password == password_corretta:
                    print(f"\nLogin effettuato con successo. Bentornato, {nome_utente}!")
                    return nome_utente

                else:
                    print("Password errata. Riprovare.")

        else:
            print("Non esiste un account con questo nome.")
            while True:
                risposta = input("Vuoi creare un nuovo account? (si/no): ").strip().lower()

                if risposta == "si":
                    print("\n=== CREAZIONE ACCOUNT ===")
                    nuovo_nome = input("Inserisci il tuo nome utente definitivo: ").strip().lower()
                    nuova_password = input("Scegli una password per il nuovo account: ").strip()

                    utenti[nuovo_nome] = nuova_password
                    salva_utente(utenti)
                    print(f"Account '{nuovo_nome}' creato con successo! ora puoi effettuare il login.\n")
                    break

                elif risposta == "no":
                    break

                else:
                    print("Risposta non valida. Riprovare.")
                    continue



def nuova_recensione(recensioni, nome_utente):
    print("\n=== NUOVA RECENSIONE ===")
    singola_recensione = {}
    singola_recensione["nome_utente"] = nome_utente
    while True:
        numero_stelle = input("Inserisci il numero di stelle (da 1 a 5): ").strip()
        if numero_stelle.isdigit() and 1 <= int(numero_stelle) <= 5:
            singola_recensione["numero_stelle"] = numero_stelle

            while True:
                aggiunta_commento = input("Vuoi aggiungere un commento sulla tua esperienza? (si/no): ").strip().lower()
                if aggiunta_commento == "si":
                    commento = input("Scrivi la tua recensione: ")
                    singola_recensione["commento"] = commento

                    recensioni.append(singola_recensione)

                    with open ("recensioni.json", "w") as file:
                        json.dump(recensioni, file, indent=4)

                    print("Grazie per il suo commento! La recensione è stata salvata.")
                    return

                elif aggiunta_commento == "no":
                    commento = "Nessun commento"
                    singola_recensione["commento"] = commento

                    recensioni.append(singola_recensione)

                    with open("recensioni.json", "w") as file:
                        json.dump(recensioni, file, indent=4)

                    print("La recensione è stata salvata.")
                    return

                else:
                    print("Risposta non valida. Riprovare.")

        else:
            print("Risposta non valida. Riprovare.")



def mostra_recensioni(recensioni):

    if not recensioni:
        print("Non ci sono ancora recensioni\n")

        while True:
            esci = input("(Premi 'enter' per tornare indietro) ")

            if esci == "":
                return
            else:
                print("(Per uscire, premi semplicemente 'ENTER')\n")

    else:
        print("\n=== LE NOSTRE RECENSIONI ===")

        conto_stelle = 0
        for s in recensioni:
            numero_stelle = int(s['numero_stelle'])
            conto_stelle += numero_stelle

        numero_recensioni = len(recensioni)

        media_stelle = conto_stelle / numero_recensioni
        print(f"Media di stelle: {media_stelle:.1f}/5")

        for r in recensioni:
            print(f"\nUtente: {r['nome_utente']}\n- Numero di stelle: {r['numero_stelle']}/5\n- Commento: {r['commento']}\n")

        while True:
            esci = input("(Premi 'enter' per uscire) ")

            if esci == "":
                return
            else:
                print("(Per uscire, premi semplicemente 'ENTER')\n")


def carica_recensioni():
    try:
        with open ("recensioni.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def carica_utenti():
    try:
        with open("utenti.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return{}



def salva_utente(utenti):
    with open("utenti.json", "w") as file:
        json.dump(utenti, file, indent=4)
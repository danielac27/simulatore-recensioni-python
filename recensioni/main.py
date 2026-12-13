import funzioni

utenti = funzioni.carica_utenti()
nome_utente = funzioni.login(utenti)

recensioni = funzioni.carica_recensioni()

while True:
    print("\n=== RECENSIONI SEASPARK HOTEL ===")
    print("1. Vedi recensioni")
    print("2. Scrivi una recensione")
    print("3. Log out")

    scelta = input("Scegli un'opzione: ").strip()

    if scelta == "1":
        funzioni.mostra_recensioni(recensioni)

    elif scelta == "2":
        funzioni.nuova_recensione(recensioni, nome_utente)


    elif scelta == "3":
        while True:
            logout = input("\nSei sicuro che vuoi uscire dall'account? (si/no): ").strip().lower()

            if logout == "si":
                print("")
                funzioni.login(utenti)
                break

            elif logout == "no":
                break

            else:
                print("Risposta non riconosciuta. Riprovare.")

    else:
        print("Comando non riconosciuto. Riprovare.")
def saisir_notes(max_notes=10):
    notes = []
    compteur = 0

    while compteur < max_notes:
        entree = input(f"Note {compteur + 1}/{max_notes} (ou 'stop' pour terminer) : ").strip()

        if entree.lower() == "stop":
            break

        try:
            note = float(entree)
            if note < 0 or note > 20:
                print("Erreur : la note doit être entre 0 et 20.")
                continue
            notes.append(note)
            compteur += 1
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue
    else:
        print("\nLimite maximale de notes atteinte.")

    return notes


seuil = 10
notes = saisir_notes(max_notes=10)

if notes:
    print("\n--- Résultats ---")
    for index, note in enumerate(notes, start=1):
        statut = "Admis" if note >= seuil else "Refusé"
        print(f"Étudiant {index} : note {note} -> {statut}")

    moyenne = sum(notes) / len(notes)
    if moyenne >= 16:
        mention = "Très Bien"
    elif moyenne >= 14:
        mention = "Bien"
    elif moyenne >= 12:
        mention = "Assez Bien"
    elif moyenne >= 10:
        mention = "Passable"
    else:
        mention = "Refusé"

    print(f"\nMoyenne : {moyenne:.2f}/20")
    print(f"Mention globale : {mention}")
else:
    print("Aucune note n'a été saisie.")
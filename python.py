#on oubtr le fichier et on separe par retour a la ligne
with open("notes.csv","r") as f:
    contenu = f.read()
    lignes = contenu.split("\n")
    block = []

    #on separe tout les mots
    for l in lignes: 
        tas = ""
        for i in l:
            if i != "," and i != "\n":
                tas += i
            else:   
                block+= [tas]
                tas = ""
        block += [tas]
        tas = ""
    #print(block)

    # on garde que la colonne des noms en commencant par la ligne 2
    noms = []
    for l in lignes[1:]:
        tas = ""
        for i in l:
            #if i != "," and i != "\n":
            if i.isdigit() :
                tas += i
            else:  
                noms+= [tas]
                tas = ""
                break
    print(noms)
    
    # on garde que les notes
    note = []
    for i in block:
        try:
            float(i)
            note += [i]
        except:
            continue

    #print(note)

    # lister les notes par etudiant
    etudiants = {}
    index = 0
    maxNote = len(note)
    #print(maxNote)
    for i in noms:
        if index < maxNote:
            etudiants[i] = note[index]
            index += 1
    #print(etudiants)






while True:
    nom=input("Bonjour,Donner une chaine de caractere :")
    print(5*"*","Menu",5*"*")
    print("1.le nombre de voyelles")
    print("2.la chaine à l'inverse")
    print("3.Est-elle un palindrome")
    print("4.le nombre de mots")
    print("5.Remplacer les espaces")
    print("6.supprimer les doublons")
    print("7.quitter le programme")
    choice=int(input("Donner un choix:"))

    if choice==1:
        voyelle="aeuoiyAEUOIY"
        c=0
        for i in nom:
            if i in voyelle:
            c+=1
        print("le nombre de voylelle est:",c)

    elif choice==2:
    reversenom=nom[::-1]
    print("votre nom renverser est:",reversenom)
elif choice==3:
    reversenom=nom[::-1]
    if nom==reversenom:
           print("votre nom est un palindrome")
    else:
        print("le nom n'est pas un palindrome")
elif choice==4:
    mot=nom.split()
    nombremot=len(mot)
    print("il y a{}".format(nombremot))
elif choice==5:
    nom=nom.replace(" ",input("Donner un separateur"))
    print(nom)
elif choice==6:
    ch=""
    for i in nom:
        if i not in ch:
            ch=ch+i
    print(ch)
elif choice==7:
    print("vous avez quitter le programme")
else:
    print("choix invalide")

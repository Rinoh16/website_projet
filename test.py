nom=input("donner votre nom:")
voyelle="aeuoiyAEUOIY"
c=0
for i in nom:
    if i in voyelle:
        c+=1
print("le nombre de voylelle est:",c)
reversenom=[nom]
reversenom=nom[::-1]
print("votre nom renverser est:",reversenom)
if nom==reversenom:
    print("votre nom est un palindrome")
else:
    print("le nom n'est pas un palindrome")
F=[1,1]
x=y=1
for i in range(13):
    z=x+y
    x=y
    y=z
    F.append(z)
print(F)
nom=input("nom:")

F=[0,1]
for i in range(13):
    F.append(F[i]+F[i+1])
print(F)
print("le rapport entre le iemme et le ieme+1 element sont:")
for i in range(14):
    print(F[i]/F[i+1])


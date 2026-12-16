import math
print("\nA) feladat")
print("")
n=9
t=[ 10, 100, 170, 350, 550, 550, 890, 1000, 1100]
i=0
while i<n-1 and t[i]!=t[i+1]:
    i+=1
if i<n-1:
    print(f"Az {i + 1}. mérési ponton már fennsíkon vagyunk.")

print("\nB) feladat")
print("")
t=[ 90, 100, 170, 350, 550, 550, 890, 1000, 1100]
min=0
for i in range(1,n):
    if t[i] < t[min]:
        min = i
print(f"A {min+1}. mérési ponton volt a legkisseb az emelkedési szög.") 

print("\n C) feladat")
print("")

osszeg=0
for i in range(n-1):
    kulonbseg=t[i+1]-t[i]
    osszeg+=math.atan(kulonbseg)
atlag=osszeg/(n-1)
print(f"Az emelkedési szögek átlaga: {atlag:.3f}")
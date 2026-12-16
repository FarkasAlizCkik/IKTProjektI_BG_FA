print("A) feladat")
n=9
t=[ 10, 100, 170, 350, 550, 550, 890, 1000, 1100]
i=0
while i<n-1 and t[i]!=t[i+1]:
    i+=1
if i<n-1:
    print(f"Az {i + 1}. mérési ponton már fennsíkon vagyunk.")

print("B) feladat")
t=[ 90, 100, 170, 350, 550, 550, 890, 1000, 1100]
min=0
for i in range(1,n):
    if t[i] < t[min]:
        min = i
print(f"A {min+1}. mérési ponton volt a legkisseb az emelkedési szög.") 
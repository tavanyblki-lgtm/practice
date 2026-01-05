a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a&b)
print(a|b)
print(a-b)
f=[]
for i in a:
    if i%2==1:
        f.append(i)
print(set(f))
z=[]
for j in b:
    if j%2==0:
        z.append(j)
print(set(z))
max=0
min=10000000000000000000000000000000000000000
for i in a:
    if i>max:
        max=i
print(max)
for j in b:
    if j<min:
        min=j
print(min)
print(a-set(f))

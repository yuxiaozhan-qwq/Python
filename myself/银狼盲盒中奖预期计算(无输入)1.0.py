import random
a = 0.2
b = 40
c = 30000
f = 0
a = 1/a
for i in range(0,c):
    d = 1
    e = 0
    for ii in range(0,b):
        if random.randint(1,d) == 1:
            d = d*a
            e += 1
    #print(str(e))
    f += e
print('\n'+str(f/c))
g = input('')

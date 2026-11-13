tab = [1, "Eh !", 3, "Oh !"]
print(type(tab))
for val in tab :
    print (val)
tab[3] = "Ah! "
for i in range(len(tab)) :
    print(tab[i])
i=0
while i < len(tab) :
    print(tab[i])
    i+=1

# Ce programme affiche
# 1
# Eh !
# 3
# Oh !
# 1
# Eh !
# 3
# Ah!
# 1
# Eh !
# 3
# Ah!
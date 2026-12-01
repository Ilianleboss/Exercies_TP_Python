L1 = [0] * 3
print("Liste :", L1)
print("Type :", type(L1))
print("ID :", id(L1))

for i, elem in enumerate(L1):
    print(f"L1[{i}] -> valeur: {elem} | type: {type(elem)} | id: {id(elem)}")

L1[1] += 1
print("Liste :", L1)
print("Type :", type(L1))
print("ID :", id(L1))


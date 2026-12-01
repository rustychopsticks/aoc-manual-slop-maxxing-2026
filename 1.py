l = {}
with open('1-input') as f:
    data = f.read()
    for line in data.splitlines():
        line = line.strip()
        id_num = int(line) 
        if id_num in l:
            l[id_num] += 1
        else:
            l[id_num] = 1



key_top_3 = sorted(l, key=l.get, reverse=True)[:3]
key_bot_3 = sorted(l, key=l.get)[:3]
a = 1
for key in key_top_3:
    a *= key

print(a)
a2 = 1
for key in key_bot_3:
    a2 *= key

print(a2)
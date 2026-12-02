roy = 'roygbv'
p = 'obbvb'

with open('2-input') as f:
    data = f.read()
    p = data.strip()

def get_distance(a, b):
    if a == b:
        return 6
    elif roy.index(a) < roy.index(b):
        return roy.index(b) - roy.index(a)
    elif roy.index(a) > roy.index(b):
        return 6 - (roy.index(a) - roy.index(b))

curr = 'r'
t = 0
for i in p:
    t += get_distance(curr, i)
    curr = i

print(t)

l = {}
for i in p:
    if i in l:
        l[i] += 1
    else:
        l[i] = 1

rearranged = 0
# any colour to itself is 6 steps
# so we just account for steps between colours, per colour if it exists
for i in l:
    rearranged += l[i] * 6 - 1
    
print(rearranged)
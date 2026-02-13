def palind(r):
    e = len(r)
    s = 0
    while s < e:
        if r[s] != r[e - 1]:
            return False 
        
        s += 1
        e -= 1
    return True

r = (1,3,2,1,2,2,3,1,2)

if palind(r):
    print("its a flip flop")
else:
    print("not a flip flop")
from itertools import product

import sys

def apply_op(op, number):
    op = op[1:-1]
    if op == "bksp":
        number = number[:-1] if number != "0" else number
        if len(number)==0:
            number = "0"
    elif "-" in op:
        number = number.replace(op[0],op[3])
    elif op == "oct":
        number = oct(int(number))[2:]
    elif "*" in op:
        i = int(number)
        i *= int(op[1])
        number = str(i)
    elif "/" in op:
        i = int(number)
        i = i // int(op[1])
        number = str(i)
    else:
        number = op[0] if number == "0" else number + op[0]
    if "b" in number:
        print(op,number)
    return number


## Part 1
if __name__ == '__main__':
    filename = sys.argv[1]
    numbers = set()
    debug = {}
    with open(filename,"r") as f:
        content = f.readlines()[0].strip()
        operations = content.split(" ")
        for comb in product(operations,repeat=3):
            number = "0"
            for op in comb:
                op = op[1:-1]
                if op == "bksp":
                    number = number[:-1] if number != "0" else number
                    if len(number)==0:
                        number = "0"
                elif "-" in op:
                    number = number.replace(op[0],op[3])
                elif op == "oct":
                    number = oct(int(number))[2:]
                elif "*" in op:
                    i = int(number)
                    i *= int(op[1])
                    number = str(i)
                elif "/" in op:
                    i = int(number)
                    i = i // int(op[1])
                    number = str(i)
                else:
                    number = op[0] if number == "0" else number + op[0]
            #debug[int(number)] = comb

            numbers.add(int(number),)
                    
        
    print(sum(numbers))
    for k in sorted(debug.keys()):
        print(f"{k} : {debug[k]}")

    ## Part 2
    """ Il faut faire un graphe des nombres. chaque noeud est un nombre
    possible, l'ensemble des voisins (graphe dirigé) est l'ensemble des
    opérations possibles.Si le nombre résultant depasse 4 nombres, on coupe
    l'edge. Sinon on rajoute le noeud au graphe. Si je retombe sur un noeud
    existant, pas besoin de continuer à explorer car la séquence sera connue.
    """
    seen = {"0"}
    pending = ["0"]

    filename = sys.argv[1]
    with open(filename,"r") as f:
        content = f.readlines()[0].strip()
        operations = content.split(" ")
        while pending:
            current = pending.pop()
            for op in operations:
                candidate = apply_op(op,current)
                if len(candidate) <= 4 and candidate not in seen:
                    pending.append(candidate)
                    seen.add(candidate)
        print(sum([int(i) for i in seen]))

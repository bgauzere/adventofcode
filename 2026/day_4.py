import sys
from itertools import permutations, combinations, combinations_with_replacement

COLORS = set("roygbv")

def verify(b1,b2):
    """ retourne un score de similarité
    """
    return len([i for i,j in zip(b1,b2) if i==j or i=="?" or j=="?"])

def gen(seq, l):
    barcode = seq*(l//len(seq) + 1)
    return barcode[:l]
    
def minimum_instruction(barcode):
    constraints = [(i,l) for i,l in enumerate(barcode) if l != "?"]
    print(constraints)
    if len(constraints) <= 1:
        return 1

    len_barcode = len(barcode)
    letters = set(barcode)
    if "?" in letters:
        letters.remove("?")
        
    # pour etre valide, mon generateur doit au moins avoir les lettres
    for seq in permutations(letters):
        if verify(gen(seq,len_barcode), barcode) == len_barcode:
            #print("".join(seq))
            return len(seq)

    
    for len_seq in range(len(letters)+1, len(barcode)+1):
        #print(len_seq)
        for letters_more in combinations_with_replacement(letters,len_seq-len(letters)):
            #print(letters_more)
            letters_cand = list(letters)
            letters_cand.extend([l for l in letters_more])
            for seq in permutations(letters_cand):
                if verify(gen(seq,len_barcode), barcode) == len_barcode:
                    #print("".join(seq))
                    return len(seq)

    return None

def part1(content):
    barcodes = [l.strip() for l in content]
    total = 0
    for barcode in barcodes:
        l = minimum_instruction(barcode)
        print(f"{barcode} : {l}")
        total += l 
    print(total)

def part2(content):
    barcode = content[0].strip()
    for l in content[1:]:
        barcode+=l.strip()
        print(barcode)
    constraints = [(i,l) for i,l in enumerate(barcode) if l != "?"]
    print(constraints)
    letters = set(barcode)
    min_length=len(letters)
    for len_seq in range(min_length, len(barcode)):
        slots = {}
        for i,color in constraints:
            pos = i%len_seq
            if pos in slots and slots[pos] != color: # conflit de contrainte, il nous faut une séquence plus longue
                break
            else:
                slots[pos] = color
        else:
            return len_seq
                
    return len(barcode)

if __name__ == '__main__':
    filename = sys.argv[1]
    with open(filename, 'r') as f:
        content = f.readlines()
        #part1(content)
        ## part 2
        print(part2(content))

import sys
from itertools import combinations
 

if __name__ == '__main__':
    filename = sys.argv[1]
    with open(filename, 'r') as f:
        content = f.readlines()
        trees = []
        for i,l in enumerate(content):
            l=l.strip()
            # find all indices of "#" in l
            indices = [j for j, l in enumerate(l) if l == '#']
            for j in indices:
                trees.append((i,j))
        print(trees)
        nb_squares = 0
        ## PART 1
        for tree in trees:
            # on regarde si tree est source d'un carré. ça l'est si :
            # 1) il existe un autre arbre (i,j1) tq j1 > j
            # 2) ET il existe un autre arbre (i1,j) tq i1 > i
            # 3) ET il existe un autbre arbre (i1,j1)
            # + cond sur la diff i1- i == j1-j
            i,j = tree
            # print(i,j)
            for tree_ur in trees: #up right
                j1 =  tree_ur[1]
                if i==tree_ur[0] and j1>j:
                    #print(f"{tree_ur=}")
                    length_square = j1 - j
                    i1 = i + length_square
                    if (i1,j) in trees and (i1,j1) in trees:
                        nb_squares += 1
                    # for tree_bl in trees: #bottom_left
                    #     if j==tree_bl[1] and tree_bl[0] > i:
                    #         print(f"{tree_bl=}")
                    #         print(f"Looking for {(tree_bl[0],tree_ur[1])}")
                    #         print((tree_bl[0],tree_ur[1]) in trees)
                    #         if (tree_bl[0],tree_ur[1]) in trees:
                    #             nb_squares += 1
                    #             print(nb_squares)
    
        print(f"{nb_squares = }")
        ## PART 2 Rotated squares Un carré = un quadruplet tel que les distances
        ## entre paires sont egales, sauf la diag \sqrt(2) * le coté Impossible
        ## de tester tous les quadruplets sauf si je les organise par ligne ?
        ## Ou sinon, on prend un vecteur que l'on tourne de 90° dans le sens
        ## horaire 3 fois
        # content = f.readlines()
        # rows = [{col for col, cell in enumerate(line.strip()) if cell == "#"} for line in content ]
        squares = set()
        trees = set(trees)
        for t1,t2 in combinations(trees,2):
            vec = (t2[0]-t1[0], t2[1]-t1[1])
          
            rot_vec = (vec[1], -vec[0])
            t3 = (t2[0]+rot_vec[0], t2[1]+rot_vec[1])
            if t3 in trees:
                rot_vec = (rot_vec[1], -rot_vec[0])
                t4 = (t3[0]+rot_vec[0], t3[1]+rot_vec[1])
                if t4 in trees:
                    squares.add(tuple(sorted([t1,t2,t3,t4])))
                    #print(f"{t1,t2,t3,t4}")
        print(f"{len(squares)}")

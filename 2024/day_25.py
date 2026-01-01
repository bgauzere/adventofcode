import sys
import numpy as np

def parse_input(filename):
    locks = []
    keys = []

    cur_item = []
    is_lock = False
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if line == "":
                if is_lock:
                    locks.append(np.array(cur_item,dtype=int))
                else:
                    keys.append(np.array(cur_item,dtype=int))
                cur_item = []
                continue

            if not cur_item:
                if line == "#####":
                    is_lock = True
                else:
                    is_lock = False
            line = line.replace("#", "1")
            line = line.replace(".", "0")
            cur_item.append(list(line))

        if is_lock:
            locks.append(np.array(cur_item,dtype=int))
        else:
            keys.append(np.array(cur_item,dtype=int))
        cur_item = []    
    
    return locks, keys

if __name__ == "__main__":
    locks, keys = parse_input(sys.argv[1])

    print(len(locks), len(keys))

    nb_ok = 0
    for lock in locks:
        for key in keys:
            if np.max(lock + key) == 1:
                nb_ok += 1
    print(nb_ok) 
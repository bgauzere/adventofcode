import sys

SEQUENCE = "roygbv"

CHAR2POS = {v:u+1 for u, v in enumerate(SEQUENCE)}



if __name__ == "__main__":
    ## PART 1 
    filename = sys.argv[1]
    print(SEQUENCE)
    print(CHAR2POS)
    with open(filename, 'r') as file:
        content = file.readlines()
        for line in content:
            line = line.strip()
            current = "r"
            distance = 0
            for mark in line:
                if CHAR2POS[mark] >  CHAR2POS[current]:
                    distance += CHAR2POS[mark] - CHAR2POS[current]
                else:
                    distance += 6 - (CHAR2POS[current] - CHAR2POS[mark])
                print(f"step : {current} => {mark} : {distance}")
                current = mark
            print(f"{distance=}")
        
        ## PART 2
        print("""------------- 
        PART 2
        ---------------        """)
        
        REORDERED_COLORS = "rvbgyo"
        CHAR2ORDER = {v:u for u, v in enumerate(REORDERED_COLORS)}
        for line in content:
            line = line.strip()
            reordered_line = sorted(line, key = lambda x: CHAR2ORDER[x])
            print("".join(reordered_line))
            current = "r"
            distance = 0
            for mark in reordered_line:
                if CHAR2POS[mark] >  CHAR2POS[current]:
                    step = CHAR2POS[mark] - CHAR2POS[current]
                else:
                    step = 6 - (CHAR2POS[current] - CHAR2POS[mark])
                distance += step
                #print(f"step : {current} => {mark} : {step}")
                current = mark
            print(f"{distance=}")
            
    

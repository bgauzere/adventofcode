import sys
from collections import defaultdict
import math

if __name__ == "__main__":
    filename = sys.argv[1]
    with open(filename, 'r') as file:
        content = file.readlines()
        data = [int(n.strip()) for n in content]
        counts = defaultdict(int)
        
        for d in data:
            counts[d] += 1

        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        print(math.prod([x[0] for x in sorted_counts[:3]]))
        print(math.prod([x[0] for x in sorted_counts[-3:]]))
        
        
        

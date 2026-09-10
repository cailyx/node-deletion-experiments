def ct_to_dotbracket(ct_file):
    pairs = {}
    seq = []
    with open(ct_file) as f:
        lines = f.readlines()
    for line in lines[1:]:
        parts = line.split()
        if len(parts) < 5:
            continue
        i = int(parts[0])
        base = parts[1]
        j = int(parts[4])
        seq.append(base)
        pairs[i] = j
    n = len(seq)
    db = ['.'] * n
    for i, j in pairs.items():
        if j != 0 and j > i:
            db[i-1] = '('
            db[j-1] = ')'
    return ''.join(seq), ''.join(db)

seq, struct = ct_to_dotbracket('dE.ct') #####EDIT HERE TO SPECIFY WHICH .ct!!
print(seq)
print(struct)
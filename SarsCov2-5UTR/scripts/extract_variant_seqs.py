wt_5utr = (
    "ATTAAAGGTTTATACCTTCCCAGGTAACAAACCAACCAACTTTCGATCTCTTGTAGATCTGTTCTCTAAA"
    "CGAACTTTAAAATCTGTGTGGCTGTCACTCGGCTGCATGCTTAGTGCACTCACGCAGTATAATTAATAAC"
    "TAATTACTGTCGTTGACAGGACACGAGTAACTCGTCTATCTTCTGCAGGCTGCTTACGGTTTCGTCCGTG"
    "TTGCAGCCGATCATCAGCACATCTAGGTTTCGTCCGGGTGTGACCGAAAGGTAAG"
)

deletions = {
    "delta_B": (85, 125),
    "delta_C": (131, 148),
    "delta_D": (168, 177), 
    "delta_E": (189, 215)
}

###mmmmmmm. sum yummy SLICING  ahead.
def create_deletion(sequence, start_nt, end_nt):
    left_flank = sequence[:start_nt - 1]
    right_flank = sequence[end_nt:]
    return left_flank + right_flank

#generate and store variants
variant_seqs = {}
for name, (start, end) in deletions.items():
    variant_seqs[name] = create_deletion(wt_5utr, start, end)
    print(f">{name} (deleted nt {start}-{end}, length: {len(variant_seqs[name])} nt)")
    print(variant_seqs[name])
    print()
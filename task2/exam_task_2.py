WINDOW = 19
THRESHOLD = 1.6


def read_hydropathy(path):
    table = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 2:
                table[parts[0].upper()] = float(parts[1])
    return table


def read_fasta(path):
    seq = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(">"):
                continue
            seq.append(line.upper())
    return "".join(seq)


def main():
    hydro = read_hydropathy("hydropathy.txt")
    seq = read_fasta("protein.fa")

    n = len(seq)
    if n < WINDOW:
        print(0)
        return

    tm_windows = []
    for i in range(n - WINDOW + 1):
        window = seq[i:i + WINDOW]
        if any(aa not in hydro for aa in window):
            continue
        mean = sum(hydro[aa] for aa in window) / WINDOW
        if mean > THRESHOLD:
            tm_windows.append((i + 1, i + WINDOW))

    if not tm_windows:
        print(0)
        return

    segments = []
    cur_start, cur_end = tm_windows[0]
    for start, end in tm_windows[1:]:
        if start <= cur_end:
            cur_end = max(cur_end, end)
        else:
            segments.append((cur_start, cur_end))
            cur_start, cur_end = start, end
    segments.append((cur_start, cur_end))

    print(len(segments))
    for s, e in segments:
        print(s, e)


if __name__ == "__main__":
    main()
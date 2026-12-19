import sys


def read_adapter(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def read_reads(path):
    reads = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                reads.append(line)
    return reads


def main():
    adapter = read_adapter("adapter.txt")
    reads = read_reads("reads.txt")

    total = len(reads)
    hits = 0
    positions = []

    for read in reads:
        pos = read.find(adapter)
        if pos != -1:
            hits += 1
            positions.append(pos + 1)  # нумерация с 1

    print(f"Всего прочтений: {total}")
    print(f"Прочтений с адаптером: {hits}")
    print(f"Доля прочтений с адаптером: {hits / total:.2f}")

    if hits > 0:
        mean_pos = sum(positions) / hits
        print(f"Средняя позиция начала адаптера: {mean_pos:.2f}")


if __name__ == "__main__":
    main()
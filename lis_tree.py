"""Tugas Praktikum 1 - Largest Monotonically Increasing Subsequence (pendekatan tree)."""

def build_tree(seq):
    # node -1 = root; anak node i = semua j > i dengan seq[j] > seq[i]
    tree = {-1: list(range(len(seq)))}
    for i in range(len(seq)):
        tree[i] = [j for j in range(i + 1, len(seq)) if seq[j] > seq[i]]
    return tree

def print_tree(tree, seq, node=-1, depth=0):
    label = "root" if node == -1 else str(seq[node])
    print("    " * depth + ("└─ " if depth else "") + label)
    for c in tree[node]:
        print_tree(tree, seq, c, depth + 1)

def longest_paths(tree, seq):
    best, result = [0], []
    def dfs(node, path):
        if not tree[node]:                      # daun
            if len(path) > best[0]:
                best[0], result[:] = len(path), [path[:]]
            elif len(path) == best[0]:
                result.append(path[:])
            return
        for c in tree[node]:
            path.append(seq[c]); dfs(c, path); path.pop()
    dfs(-1, [])
    return best[0], result

def main():
    while True:
        raw = input("Masukkan deret bilangan (pisah spasi/koma), kosong = keluar: ").strip()
        if not raw:
            break
        try:
            seq = [int(x) for x in raw.replace(",", " ").split()]
        except ValueError:
            print("Input harus bilangan bulat!\n"); continue
        tree = build_tree(seq)
        if input("Tampilkan tree? (y/n): ").lower() == "y":
            print_tree(tree, seq)
        n, paths = longest_paths(tree, seq)
        print(f"\nPanjang LIS = {n}  (jumlah solusi: {len(paths)})")
        for p in paths:
            print("  ", " -> ".join(map(str, p)))
        print()

if __name__ == "__main__":
    main()

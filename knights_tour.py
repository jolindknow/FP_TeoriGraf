"""Tugas Praktikum - The Knight's Tour (open & closed tour)
dengan backtracking + heuristik Warnsdorff."""

# urutan ini juga menjadi penentu kalau nilai heuristik seri
MOVES = [(2,1),(2,-1),(1,2),(-1,2),(-2,1),(-2,-1),(1,-2),(-1,-2)]

def neighbors(n, r, c, board):
    return [(r+dr, c+dc) for dr, dc in MOVES
            if 0 <= r+dr < n and 0 <= c+dc < n and board[r+dr][c+dc] == 0]

def attacks(a, b):
    return (abs(a[0]-b[0]), abs(a[1]-b[1])) in ((1,2),(2,1))

def tour(n, start, closed, limit=2_000_000):
    # closed tour dicari dari pojok, lalu rutenya digeser ke titik awal pilihan
    origin = (0, 0) if closed else start
    board = [[0]*n for _ in range(n)]
    board[origin[0]][origin[1]] = 1
    path = [origin]
    calls = 0

    def priority(p):
        return len(neighbors(n, *p, board))          # Warnsdorff

    def solve(pos, step):
        nonlocal calls
        calls += 1
        if calls > limit: return False
        if step == n*n: return not closed or attacks(pos, origin)
        # pangkas: harus masih ada kotak kosong untuk kembali ke awal
        if closed and not neighbors(n, *origin, board): return False
        for nxt in sorted(neighbors(n, *pos, board), key=priority):
            board[nxt[0]][nxt[1]] = step + 1
            path.append(nxt)
            if solve(nxt, step + 1): return True
            board[nxt[0]][nxt[1]] = 0                # backtrack
            path.pop()
        return False

    if not solve(origin, 1): return None, None

    if closed:
        i = path.index(start)
        path = path[i:] + path[:i]
        for step, (r, c) in enumerate(path, 1):
            board[r][c] = step
    return board, path

def print_board(board):
    w = len(str(len(board)**2))
    for row in board:
        print(" ".join(str(x).rjust(w) for x in row))

def draw(path, n, closed, fname):
    try:
        import matplotlib; matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib belum terinstall, gambar dilewati (pip install matplotlib)"); return
    fig, ax = plt.subplots(figsize=(6, 6))
    for i in range(n+1):                               # garis kotak papan
        ax.plot([0, n], [i, i], color="#bbbbbb", lw=1)
        ax.plot([i, i], [0, n], color="#bbbbbb", lw=1)
    pts = [(c+.5, n-1-r+.5) for r, c in path]
    if closed: pts.append(pts[0])                      # kembali ke awal
    xs, ys = zip(*pts)
    ax.plot(xs, ys, "k-", lw=1.5)
    ax.plot(xs[0], ys[0], "ko", ms=8)                  # titik awal
    if len(pts) > 1:                                   # panah di akhir
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color="k", lw=1.5,
                                    mutation_scale=18, shrinkA=0, shrinkB=6 if closed else 0))
    ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(fname, dpi=120, bbox_inches="tight"); plt.close(fig)
    print("Rute disimpan ke", fname)

def main():
    n = int(input("Ukuran papan N (default 8): ") or 8)
    r = int(input(f"Baris awal 1-{n} (default 1): ") or 1) - 1
    c = int(input(f"Kolom awal 1-{n} (default 5): ") or min(5, n)) - 1
    mode = input("Jenis tour: (o)pen / (c)losed (default open): ").lower()
    closed = mode.startswith("c")

    if not (0 <= r < n and 0 <= c < n):
        print("Titik awal di luar papan."); return
    if closed and (n % 2 or n < 6):
        print("Closed tour tidak ada untuk N ganjil atau N < 6."); return
    if n < 5 and n != 1:
        print("Tour penuh tidak ada untuk N = 2,3,4."); return
    if not closed and n % 2 and (r + c) % 2:
        print("Untuk N ganjil, open tour tidak ada dari kotak ini."); return

    board, path = tour(n, (r, c), closed)
    if not board:
        print("Solusi tidak ditemukan."); return

    print("\nUrutan langkah pada papan:"); print_board(board)
    print("\nRute:", " ".join(f"{chr(97+cc)}{n-rr}" for rr, cc in path))
    if closed: print("Langkah terakhir menyerang kotak awal -> closed tour")
    draw(path, n, closed, "rute_knights_tour.png")

if __name__ == "__main__":
    main()
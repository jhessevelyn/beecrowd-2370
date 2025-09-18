# beecrowd2370.py
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    try:
        n = int(next(it))
        t = int(next(it))
    except StopIteration:
        return
    students = []
    for _ in range(n):
        try:
            name = next(it)
            h = int(next(it))
        except StopIteration:
            break
        students.append((h, name))
    # Ordena por habilidade decrescente
    students.sort(key=lambda x: -x[0])
    # Distribui em round-robin entre os T times
    teams = [[] for _ in range(t)]
    for i, (_, name) in enumerate(students):
        teams[i % t].append(name)
    # Imprime os times
    out_lines = []
    for i in range(t):
        out_lines.append(f"Time {i+1}")
        teams[i].sort()
        out_lines.extend(teams[i])
        out_lines.append("")  # linha em branco após cada time
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()

def main():
    import sys
    data = sys.stdin.read().splitlines()
    
    if not data:
        return
    
    first_line = data[0].split()
    n = int(first_line[0])
    t = int(first_line[1])
    
    students = []
    for i in range(1, n + 1):
        line = data[i].split()
        name = line[0]
        skill = int(line[1])
        students.append((name, skill))
    
    # Ordenar alunos por habilidade (decrescente) e depois por nome (alfabético)
    students.sort(key=lambda x: (-x[1], x[0]))
    
    teams = [[] for _ in range(t)]
    
    # Distribuir alunos alternadamente entre os times
    for i, student in enumerate(students):
        team_index = i % t
        teams[team_index].append(student[0])
    
    # Ordenar cada time alfabeticamente e imprimir
    for i, team in enumerate(teams):
        team.sort()
        print(f"Time {i + 1}")
        for player in team:
            print(player)
        print()

if __name__ == "__main__":
    main()

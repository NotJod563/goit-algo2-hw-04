from collections import deque

# Функція для пошуку збільшуючого шляху (BFS)
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()
        for neighbor in range(len(capacity_matrix)):
            if not visited[neighbor] and capacity_matrix[current_node][neighbor] - flow_matrix[current_node][neighbor] > 0:
                parent[neighbor] = current_node
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)
    return False

# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, sink):
    num_nodes = len(capacity_matrix)
    flow_matrix = [[0] * num_nodes for _ in range(num_nodes)]
    parent = [-1] * num_nodes
    max_flow = 0

    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        path_flow = float('Inf')
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(path_flow, capacity_matrix[previous_node][current_node] - flow_matrix[previous_node][current_node])
            current_node = previous_node

        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        max_flow += path_flow

    return max_flow, flow_matrix

# === Побудова графа для задачі ===
# Нумерація:
# 0 — суперджерело
# 1 — Термінал 1
# 2 — Термінал 2
# 3-6 — Склади (Склад 1..4)
# 7-20 — Магазини (М1..М14)
# 21 — суперсток

n = 22
capacity_matrix = [[0]*n for _ in range(n)]

# суперджерело → термінали
capacity_matrix[0][1] = 9999
capacity_matrix[0][2] = 9999

# Термінал 1 → Склади
capacity_matrix[1][3] = 25
capacity_matrix[1][4] = 20
capacity_matrix[1][5] = 15

# Термінал 2 → Склади
capacity_matrix[2][5] = 15
capacity_matrix[2][6] = 30
capacity_matrix[2][4] = 10

# Склад 1 → Магазини
capacity_matrix[3][7] = 15
capacity_matrix[3][8] = 10
capacity_matrix[3][9] = 20

# Склад 2 → Магазини
capacity_matrix[4][10] = 15
capacity_matrix[4][11] = 10
capacity_matrix[4][12] = 25

# Склад 3 → Магазини
capacity_matrix[5][13] = 20
capacity_matrix[5][14] = 15
capacity_matrix[5][15] = 10

# Склад 4 → Магазини
capacity_matrix[6][16] = 20
capacity_matrix[6][17] = 10
capacity_matrix[6][18] = 15
capacity_matrix[6][19] = 5
capacity_matrix[6][20] = 10

# Магазини → суперсток
for i in range(7, 21):
    capacity_matrix[i][21] = 9999

# Запускаємо Едмондса-Карпа
max_flow, flow_matrix = edmonds_karp(capacity_matrix, 0, 21)

print("Максимальний потік:", max_flow)

# === Формуємо таблицю термінал → магазин ===
terminals = {1: "Термінал 1", 2: "Термінал 2"}
shops = {
    7: "Магазин 1", 8: "Магазин 2", 9: "Магазин 3",
    10: "Магазин 4", 11: "Магазин 5", 12: "Магазин 6",
    13: "Магазин 7", 14: "Магазин 8", 15: "Магазин 9",
    16: "Магазин 10", 17: "Магазин 11", 18: "Магазин 12",
    19: "Магазин 13", 20: "Магазин 14"
}

print("\nТаблиця потоків:")
print("{:<12} {:<12} {:<10}".format("Термінал", "Магазин", "Потік"))

# проходимо по всіх шляхах Термінал → ... → Магазин
for t in terminals:
    for s in shops:
        # шукаємо фактичний потік із Термінала в цей магазин через будь-який склад
        flow_value = 0
        for mid in range(3, 7):  # склади
            if flow_matrix[mid][s] > 0 and flow_matrix[t][mid] >= 0:
                flow_value += flow_matrix[mid][s]
        if flow_value > 0:
            print("{:<12} {:<12} {:<10}".format(terminals[t], shops[s], flow_value))

import heapq      # Черга з пріоритетом (для алгоритму Прима)
import time       # Вимірювання часу виконання
import random     # Генерація випадкових чисел


# Генерація випадкового неорієнтованого графа
# num_nodes — кількість вершин
# density — щільність графа, визначає кількість ребер
def generate_graph(num_nodes, density, max_weight=20):
    max_edges = num_nodes * (num_nodes - 1) // 2   # Максимально можливе число ребер
    target_edges = int(max_edges * density)        # Реальна кількість ребер
    edges = set()

    while len(edges) < target_edges:
        u = random.randint(1, num_nodes)
        v = random.randint(1, num_nodes)
        if u != v:
            w = random.randint(1, max_weight)
            edge = tuple(list(sorted((u, v))) + [w])
            edges.add(edge)

    return list(edges)


# Перетворення списку ребер у список суміжності
# Потрібно для зручної роботи алгоритму Прима
def create_adj_list(edges):
    adj = {}
    for u, v, w in edges:
        adj.setdefault(u, []).append((v, w))
        adj.setdefault(v, []).append((u, w))
    return adj


# Алгоритм Прима
# Будує мінімальне остовне дерево, додаючи найменші ребра
def prim(edges):
    comparisons = 0
    assignments = 0

    if not edges:
        return 0, comparisons, assignments

    adj = create_adj_list(edges)
    assignments += 1

    visited = set()          # Вершини, вже включені в МОД
    assignments += 1

    start_node = list(adj.keys())[0]
    visited.add(start_node)
    assignments += 2

    # Купа для вибору ребра з мінімальною вагою
    min_heap = [(w, start_node, v) for v, w in adj[start_node]]
    heapq.heapify(min_heap)
    assignments += 1

    mst_weight = 0
    assignments += 1

    print("\nАЛГОРИТМ ПРИМА")

    while min_heap and len(visited) < len(adj):
        comparisons += 1

        w, u, v = heapq.heappop(min_heap)
        assignments += 3

        comparisons += 1
        if v in visited:
            continue

        visited.add(v)
        mst_weight += w
        assignments += 2

        print(f"Обрано ребро: {u}-{v}, Вага: {w}")

        # Додаємо нові ребра з поточної вершини
        for nei, weight in adj[v]:
            comparisons += 1
            if nei not in visited:
                heapq.heappush(min_heap, (weight, v, nei))
                assignments += 1

    print(f"Сумарна вага МОД (Прима): {mst_weight}")
    return mst_weight, comparisons, assignments


# Структура Union-Find
# Використовується в алгоритмі Крускала для перевірки циклів
class UnionFind:
    def __init__(self, nodes):
        self.parent = {x: x for x in nodes}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)
        if rx != ry:
            self.parent[rx] = ry
            return True
        return False


# Алгоритм Крускала
# Сортує ребра за вагою та поступово додає їх до МОД
def kruskal(edges):
    comparisons = 0
    assignments = 0

    if not edges:
        return 0, comparisons, assignments

    nodes = set()
    for u, v, _ in edges:
        nodes.add(u)
        nodes.add(v)
        assignments += 2

    uf = UnionFind(nodes)
    assignments += 1

    sorted_edges = sorted(edges, key=lambda x: x[2])
    assignments += 1

    mst_weight = 0
    assignments += 1

    print("\nАЛГОРИТМ КРУСКАЛА")

    for u, v, w in sorted_edges:
        comparisons += 1
        if uf.union(u, v):
            mst_weight += w
            assignments += 1
            print(f"Обрано ребро: {u}-{v}, Вага: {w}")

    print(f"Сумарна вага МОД (Крускал): {mst_weight}")
    return mst_weight, comparisons, assignments


# Головна функція програми
# Генерує графи різної щільності та порівнює алгоритми
def main():
    num_nodes = 10
    densities = {
        "Розріджений": 0.2,
        "Середній": 0.5,
        "Щільний": 0.8
    }

    results = []

    for name, density in densities.items():
        print(f"\n{name.upper()} ГРАФ (щільність {density})")

        edges = generate_graph(num_nodes, density)

        print("Вхідні ребра графа:")
        for u, v, w in edges:
            print(f"{u}-{v}, Вага: {w}")

        start = time.perf_counter()
        prim_w, prim_cmp, prim_asg = prim(edges)
        prim_time = time.perf_counter() - start

        start = time.perf_counter()
        kr_w, kr_cmp, kr_asg = kruskal(edges)
        kr_time = time.perf_counter() - start

        results.append(
            (name,
             prim_time, prim_w, prim_cmp, prim_asg,
             kr_time, kr_w, kr_cmp, kr_asg)
        )

    print("\nПОРІВНЯННЯ АЛГОРИТМІВ ПРИМА ТА КРУСКАЛА\n")
    print(f"{'Тип графа':<12} {'Алгоритм':<9} {'Час (с)':<10} "
          f"{'Порівнянь':<10} {'Присвоєнь':<10} {'Вага МОД'}")
    print("-" * 75)

    for r in results:
        print(f"{r[0]:<12} {'Прима':<9} {r[1]:<10.6f} "
              f"{r[3]:<10} {r[4]:<10} {r[2]}")
        print(f"{r[0]:<12} {'Крускал':<9} {r[5]:<10.6f} "
              f"{r[7]:<10} {r[8]:<10} {r[6]}")
        print("-" * 75)


if __name__ == "__main__":
    main()

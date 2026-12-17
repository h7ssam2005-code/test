class UnionFind:
    def __init__(self, nodes):
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in nodes}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, set1, set2):
        root1 = self.find(set1)
        root2 = self.find(set2)

        if root1 == root2:
            return False

        if self.rank[root1] < self.rank[root2]:
            self.parent[root1] = root2
        elif self.rank[root1] > self.rank[root2]:
            self.parent[root2] = root1
        else:
            self.parent[root2] = root1
            self.rank[root1] += 1
        return True


def design_road_network(cities, roads):
    sorted_roads = sorted(roads, key=lambda road: road[2])
    uf = UnionFind(cities)

    mst_roads = []
    total_cost = 0

    for u, v, cost in sorted_roads:
        if uf.union(u, v):
            mst_roads.append((u, v, cost))
            total_cost += cost
            if len(mst_roads) == len(cities) - 1:
                break

    return mst_roads, total_cost


def render_text_map(cities, all_roads, selected_roads):
    selected_set = set()
    for u, v, _ in selected_roads:
        selected_set.add(tuple(sorted((u, v))))

    adjacency = {city: [] for city in cities}
    for u, v, cost in all_roads:
        is_selected = tuple(sorted((u, v))) in selected_set
        status = "SELECTED [MST]" if is_selected else "unused"
        adjacency[u].append((v, cost, is_selected, status))
        adjacency[v].append((u, cost, is_selected, status))

    print("\n================ CHEAPEST CONNECTED MAP ================")
    for city in cities:
        print(f"[{city}]")
        connections = sorted(adjacency[city], key=lambda x: (not x[2], x[1]))
        if not connections:
            print("    └── (No roads)")
            continue

        for idx, (neighbor, cost, is_selected, status) in enumerate(connections):
            connector = "└──" if idx == len(connections) - 1 else "├──"
            marker = "★" if is_selected else "·"
            print(f"    {connector} {marker}---(cost: {cost})---> {neighbor}  ({status})")
    print("========================================================\n")


def main():
    cities = ["Cairo", "Giza", "Mansoura", "Alexandria", "Tanta"]

    roads = [
        ("Cairo", "Giza", 15),
        ("Cairo", "Tanta", 85),
        ("Giza", "Tanta", 95),
        ("Tanta", "Mansoura", 45),
        ("Tanta", "Alexandria", 110),
        ("Mansoura", "Alexandria", 140),
        ("Cairo", "Mansoura", 120),
    ]

    selected_roads, total_cost = design_road_network(cities, roads)

    print("Selected roads with minimum cost:")
    for u, v, cost in selected_roads:
        print(f"  - {u} <-> {v} : cost = {cost}")

    print(f"\nTotal minimum cost to connect all cities: {total_cost}")

    render_text_map(cities, roads, selected_roads)

    if len(selected_roads) < len(cities) - 1:
        print("Warning: Some cities are unreachable; the network is not fully connected.")


if __name__ == "__main__":
    main()

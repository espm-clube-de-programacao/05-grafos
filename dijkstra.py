import heapq

def criar_grafo(n):
    # g[u] = lista de (v, peso)
    return [[] for _ in range(n)]

def adicionar_aresta(g, u, v, w):
    g[u].append((v, w))
    g[v].append((u, w))

# ---------- Dijkstra (pesos >= 0) ----------
def dijkstra(g, inicio):
    n = len(g)
    if not (0 <= inicio < n):
        return [], []

    INF = float('inf')
    dist = [INF] * n
    pai  = [-1]  * n
    dist[inicio] = 0.0

    heap = [(0.0, inicio)]  # (distância, vértice)

    while heap:
        du, u = heapq.heappop(heap)
        if du != dist[u]:              # entrada “velha” no heap
            continue
        for v, w in g[u]:
            if w < 0:
                raise ValueError("Dijkstra requer pesos não negativos.")
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                pai[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, pai

# (Opcional) reconstrói caminho start -> alvo
def caminho(pai, alvo):
    if alvo == -1:
        return []
    cam = []
    v = alvo
    while v != -1:
        cam.append(v)
        v = pai[v]
    return list(reversed(cam))

# ---------- Exemplo ----------
g = criar_grafo(6)  # 0..5
adicionar_aresta(g, 0, 2, 6)
adicionar_aresta(g, 0, 1, 2)
adicionar_aresta(g, 1, 2, 1)
adicionar_aresta(g, 1, 3, 3)
adicionar_aresta(g, 1, 4, 2)
adicionar_aresta(g, 2, 4, 4)
adicionar_aresta(g, 3, 5, 4)
adicionar_aresta(g, 4, 5, 2)
adicionar_aresta(g, 3, 4, 2)

dist, pai = dijkstra(g, 0)
print("Distâncias mínimas a partir de 0:", dist)
print("Caminho 0->5:", caminho(pai, 5))

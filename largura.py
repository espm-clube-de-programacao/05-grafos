
def criar_grafo(n):
    # g[u] = lista de (v, peso)
    return [[] for _ in range(n)]

def adicionar_aresta(g, u, v, w):
    g[u].append((v, w))
    g[v].append((u, w))

def largura(g, inicio):
    n = len(g)
    if not (0 <= inicio < n):
        return []

    visitado = [False] * n
    ordem = []
    fila = [inicio]  
    i = 0

    visitado[inicio] = True
    while i < len(fila):
        u = fila[i]; 
        i += 1   
        ordem.append(u)
        for v, _ in g[u]:
            if not visitado[v]:
                visitado[v] = True
                fila.append(v)
    return ordem



# -------- Exemplo --------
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

print("BFS a partir do 0:", largura(g, 0))


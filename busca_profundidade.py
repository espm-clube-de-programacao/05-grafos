''' o código a seguir é empregado para um grafo não direcionado e ponderado.
    o grafo será representado por uma lista de tuplas, ou seja, será representado
    por uma lista de adjacência'''

def criar_grafo(n):
    return [[] for _ in range(n)]

def adicionar_aresta(g, u, v, w):
    g[u].append((v, w))
    g[v].append((u, w))

def profundidade(g, inicio):
    n = len(g)
    if not (0 <= inicio < n):
        return []

    visitado = [False] * n
    ordem = []
    pilha = [inicio]

    while pilha:
        u = pilha.pop()
        if visitado[u]:
            continue
        
        visitado[u] = True
        ordem.append(u)
        
        # pode ser utilizado reversed ou não
        for v, _ in reversed(g[u]):
            if not visitado[v]:
                pilha.append(v)
    return ordem

# Exemplo rápido
g = criar_grafo(6)
adicionar_aresta(g, 0, 2, 6)
adicionar_aresta(g, 0, 1, 2)
adicionar_aresta(g, 1, 2, 1)
adicionar_aresta(g, 1, 3, 3)
adicionar_aresta(g, 1, 4, 2)
adicionar_aresta(g, 2, 4, 4)
adicionar_aresta(g, 3, 5, 4)
adicionar_aresta(g, 4, 5, 2)
adicionar_aresta(g, 3, 4, 2)


print(profundidade(g, 0))  # ex.: [0, 1, 3, 2, 4]

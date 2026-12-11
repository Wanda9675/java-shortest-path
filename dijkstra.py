import heapq


def build_graph(edges):
    graph = {}
    for a, b, jarak in edges:
        graph.setdefault(a, {})[b] = jarak
        graph.setdefault(b, {})[a] = jarak
    return graph


def shortest_path(edges, start, goal):
    graph = build_graph(edges)
    jarak = {kota: float("inf") for kota in graph}
    jarak[start] = 0
    sebelumnya = {}
    antrian = [(0, start)]

    while antrian:
        d, kota = heapq.heappop(antrian)
        if d > jarak[kota]:
            continue
        if kota == goal:
            break
        for tetangga, bobot in graph[kota].items():
            baru = d + bobot
            if baru < jarak[tetangga]:
                jarak[tetangga] = baru
                sebelumnya[tetangga] = kota
                heapq.heappush(antrian, (baru, tetangga))

    if jarak[goal] == float("inf"):
        return None, []

    rute = [goal]
    while rute[-1] != start:
        rute.append(sebelumnya[rute[-1]])
    rute.reverse()
    return jarak[goal], rute
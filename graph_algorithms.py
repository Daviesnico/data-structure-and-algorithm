"""Dijkstra and Prim starter functions for weighted adjacency-list graphs."""


import heapq


def dijkstra(graph, start):
    distances = {v: float("inf") for v in graph}
    previous = {v: None for v in graph}
    if start not in graph:
        raise KeyError(f"Unknown start vertex: {start}")
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        distance, vertex = heapq.heappop(queue)
        if distance != distances[vertex]:
            continue
        for neighbour, weight in graph[vertex].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights.")
            candidate = distance + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                previous[neighbour] = vertex
                heapq.heappush(queue, (candidate, neighbour))
    return distances, previous


def reconstruct_path(previous, start, target):
    path, current = [], target
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous.get(current)
    path.reverse()
    return path if path and path[0] == start else []


def prim(graph, start):
    if start not in graph:
        raise KeyError(f"Unknown start vertex: {start}")
    visited = {start}
    edges = [(w, start, v) for v, w in graph[start].items()]
    heapq.heapify(edges)
    mst = []
    while edges and len(visited) < len(graph):
        weight, u, v = heapq.heappop(edges)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, weight))
        for neighbour, w in graph[v].items():
            if neighbour not in visited:
                heapq.heappush(edges, (w, v, neighbour))
    if len(visited) != len(graph):
        raise ValueError("Graph is disconnected.")
    return mst


# Exact assignment edges will be entered and checked in the graph phase.
GRAPH_FIGURE_1 = {}
GRAPH_FIGURE_2 = {}

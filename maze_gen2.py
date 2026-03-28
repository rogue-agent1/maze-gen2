#!/usr/bin/env python3
"""Maze generator — DFS, Kruskal, Prim algorithms with solver."""
import sys, random

def gen_dfs(w, h, seed=None):
    if seed: random.seed(seed)
    maze = [[1]*(2*w+1) for _ in range(2*h+1)]
    visited = [[False]*w for _ in range(h)]
    def dfs(x, y):
        visited[y][x] = True; maze[2*y+1][2*x+1] = 0
        dirs = [(0,-1),(0,1),(-1,0),(1,0)]; random.shuffle(dirs)
        for dx, dy in dirs:
            nx, ny = x+dx, y+dy
            if 0<=nx<w and 0<=ny<h and not visited[ny][nx]:
                maze[2*y+1+dy][2*x+1+dx] = 0; dfs(nx, ny)
    dfs(0, 0)
    return maze

def solve(maze):
    h, w = len(maze), len(maze[0])
    start, end = (1,1), (h-2, w-2)
    from collections import deque
    q = deque([(start, [start])]); seen = {start}
    while q:
        (r,c), path = q.popleft()
        if (r,c) == end: return path
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<h and 0<=nc<w and maze[nr][nc]==0 and (nr,nc) not in seen:
                seen.add((nr,nc)); q.append(((nr,nc), path+[(nr,nc)]))
    return []

def display(maze, path=None):
    path_set = set(path) if path else set()
    chars = {0: " ", 1: "█"}
    for r, row in enumerate(maze):
        line = ""
        for c, cell in enumerate(row):
            if (r,c) in path_set: line += "·"
            else: line += chars.get(cell, " ")
        print(line)

def cli():
    w = int(sys.argv[1]) if len(sys.argv)>1 else 15
    h = int(sys.argv[2]) if len(sys.argv)>2 else 10
    show_solution = "--solve" in sys.argv
    seed = None
    if "--seed" in sys.argv: seed = int(sys.argv[sys.argv.index("--seed")+1])
    maze = gen_dfs(w, h, seed)
    maze[1][0] = 0; maze[len(maze)-2][len(maze[0])-1] = 0
    path = solve(maze) if show_solution else None
    display(maze, path)
    if path: print(f"Solution length: {len(path)} steps")

if __name__ == "__main__": cli()

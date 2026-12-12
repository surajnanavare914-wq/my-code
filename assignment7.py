import heapq
from itertools import permutations
INF=float('inf')

def dijkstra(graph,src):
    dist=[INF]*len(graph)
    dist[src]=0
    pq=[(0,src)]
    while pq:
        d,u=heapq.heappop(pq)
        if d>dist[u]:
            continue
        for v,t in graph[u]:
            if d+t<dist[v]:
                dist[v]=d+t
                heapq.heappush(pq,(dist[v],v))
    return dist

n=int(input("Total location (0=Pizza Shop):"))            
e=int(input("Total roads:"))
graph=[[]for _ in range(n)]

for _ in range(e):
    u,v,t=map(int,input().split())
    graph[u].append((v,t))
    graph[v].append((u,t))


    d=[dijkstra(graph,i)for i in range(n)]
    best=INF
    best_route=[]
    for order in permutations(range(1,n)):
        route=[0]+list(order)+[0]
        cost=sum(d[a][b] for a,b in zip(route,route[1:]))
        if cost<best:
            best=cost
            best_route=route

if best==INF:
    print("some location can not searched")
else:
    print("Best Delivery Route","->".join(map(str,best_route)))
    print("Total Minimum Time:",best)             

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图论专题：MST 与最短路径；需要 networkx、matplotlib。
运行：python 图论专题_双案例验证.py
预期：MST=63 km；Dijkstra=24 h，路径 0→1→2→4→3→7→8。
"""
import itertools
import heapq
import json
import sys
import platform
from pathlib import Path
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_path = Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
if font_path.exists():
    font_manager.fontManager.addfont(str(font_path))
    plt.rcParams['font.sans-serif'] = ['Noto Sans CJK JP', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

E1 = [
    (1,2,14), (1,3,18), (2,3,13), (2,4,18), (2,5,16),
    (3,4,12), (3,5,16), (4,5,14), (4,6,19), (5,6,10)
]
E2 = [
    (0,1,4), (0,2,8), (1,2,3), (1,3,8), (2,4,1),
    (2,5,6), (3,4,2), (3,6,7), (3,7,4), (4,5,6),
    (5,7,2), (6,7,14), (6,8,9), (7,8,10)
]
EXPECTED_MST = {(5,6), (3,4), (2,3), (1,2), (4,5)}
EXPECTED_PATH = [0,1,2,4,3,7,8]


def custom_kruskal(vertices, edges):
    parent = {v:v for v in vertices}
    rank = {v:0 for v in vertices}
    def find(v):
        if parent[v]!=v:
            parent[v]=find(parent[v])
        return parent[v]
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra==rb:return False
        if rank[ra]<rank[rb]:ra,rb=rb,ra
        parent[rb]=ra
        if rank[ra]==rank[rb]:rank[ra]+=1
        return True
    steps=[]; chosen=[]
    for u,v,w in sorted(edges,key=lambda e:(e[2],e[0],e[1])):
        accept=union(u,v)
        steps.append((u,v,w,'选中' if accept else '舍弃（成环）'))
        if accept: chosen.append((u,v,w))
    return chosen,steps


def custom_dijkstra(vertices, edges, start):
    adj={v:[] for v in vertices}
    for u,v,w in edges:
        adj[u].append((v,w)); adj[v].append((u,w))
    dist={v:float('inf') for v in vertices}
    pred={v:None for v in vertices}
    dist[start]=0
    pq=[(0,start)]; settled=set(); rows=[]
    while pq:
        d,u=heapq.heappop(pq)
        if u in settled:continue
        settled.add(u)
        for v,w in adj[u]:
            if d+w < dist[v]:
                dist[v]=d+w
                pred[v]=u
                heapq.heappush(pq,(dist[v],v))
        rows.append((u,d,dict(dist)))
    return dist,pred,rows


def path_from_predecessors(pred,start,end):
    path=[]; v=end
    while v is not None:
        path.append(v)
        if v==start:return path[::-1]
        v=pred[v]
    return []


def draw_graph(G, selected, positions, fname, title, unit):
    fig,ax=plt.subplots(figsize=(10.2,5.1))
    others=[(u,v) for u,v in G.edges if tuple(sorted((u,v))) not in selected]
    highlight=[(u,v) for u,v in G.edges if tuple(sorted((u,v))) in selected]
    nx.draw_networkx_edges(G,positions,edgelist=others,edge_color='#C5CEDB',width=1.7,ax=ax)
    nx.draw_networkx_edges(G,positions,edgelist=highlight,edge_color='#DC6934',width=3.4,ax=ax)
    nx.draw_networkx_nodes(G,positions,node_color='#E9F1FA',edgecolors='#28517E',node_size=900,linewidths=1.6,ax=ax)
    nx.draw_networkx_labels(G,positions,font_size=12,font_weight='bold',font_color='#183654',ax=ax)
    labels={(u,v):str(w['weight']) for u,v,w in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G,positions,edge_labels=labels,font_size=10,rotate=False,bbox={'boxstyle':'round,pad=0.13','facecolor':'white','edgecolor':'none','alpha':0.86},ax=ax)
    ax.set_title(title,fontsize=14,pad=16,color='#183654')
    ax.text(0.02,0.01,f'橙色：最优解边 · 权重单位：{unit}',transform=ax.transAxes,fontsize=10,color='#65758B')
    ax.axis('off'); fig.tight_layout()
    fig.savefig(fname,dpi=190,bbox_inches='tight',facecolor='white')
    plt.close(fig)


def main():
    out=Path(__file__).resolve().parent
    G1=nx.Graph();G1.add_weighted_edges_from(E1)
    mst=nx.minimum_spanning_tree(G1,algorithm='kruskal')
    val=sum(data['weight'] for *_,data in mst.edges(data=True))
    canonical={tuple(sorted((u,v))) for u,v in mst.edges()}
    assert val==63 and canonical==EXPECTED_MST, (val,canonical)
    chosen,steps=custom_kruskal(range(1,7),E1)
    assert set(tuple(sorted((u,v))) for u,v,_ in chosen)==canonical
    assert sum(w for _,_,w in chosen)==val
    # 独立穷举核验：C(10,5)=252 个候选边集合，严格寻找最优生成树。
    feasible=[]
    for combo in itertools.combinations(E1,5):
        H=nx.Graph();H.add_nodes_from(range(1,7));H.add_weighted_edges_from(combo)
        if nx.is_tree(H):
            feasible.append((sum(e[2] for e in combo),combo))
    best=min(cost for cost,_ in feasible)
    ties=sum(cost==best for cost,_ in feasible)
    assert best==63 and ties==1

    G2=nx.Graph();G2.add_weighted_edges_from(E2)
    path=nx.shortest_path(G2,0,8,weight='weight',method='dijkstra')
    length=nx.shortest_path_length(G2,0,8,weight='weight',method='dijkstra')
    dist,pred,rows=custom_dijkstra(range(9),E2,0)
    assert length==24 and path==EXPECTED_PATH
    assert dist[8]==length and path_from_predecessors(pred,0,8)==path
    # 再以所有简单路径穷举核验，独立排除更短路线。
    all_routes=list(nx.all_simple_paths(G2,0,8))
    route_costs=[sum(G2[a][b]['weight'] for a,b in zip(r,r[1:])) for r in all_routes]
    assert min(route_costs)==24
    min_routes=[r for r,c in zip(all_routes,route_costs) if c==24]
    assert min_routes==[EXPECTED_PATH]

    pos1={1:(0.2,1.1),2:(1.8,2.2),3:(3.4,1.65),4:(5.15,1.95),5:(6.7,1),6:(8.4,1.5)}
    draw_graph(G1,canonical,pos1,out/'图一_通信光缆最小生成树.png','应用题1：最小生成树（63 km）','km')
    pos2={0:(0,1.6),1:(1.5,2.7),2:(2.9,1.25),3:(4.3,2.65),4:(4.4,0.65),5:(6.0,0.65),6:(6.0,3.0),7:(7.5,1.65),8:(9.3,1.8)}
    path_edges={tuple(sorted((u,v))) for u,v in zip(path,path[1:])}
    draw_graph(G2,path_edges,pos2,out/'图二_应急运输最短路径.png','应用题2：最短通行时间（24 h）','h')
    report={
        'execution_status':'PASS',
        'python':sys.version.split()[0],
        'networkx':nx.__version__,
        'matplotlib':matplotlib.__version__,
        'platform':platform.platform(),
        'problem1':{'mst_weight_km':val,'mst_edges':sorted([list(e) for e in canonical]),'custom_kruskal_steps':steps,
                    'brute_force_candidate_subsets':252,'feasible_trees':len(feasible),'brute_force_minimum':best,'number_of_optimal_trees':ties},
        'problem2':{'shortest_time_hours':length,'shortest_path':path,'distances_from_0':dist,
                    'dijkstra_settle_order':[r[0] for r in rows],'dijkstra_rows':rows,
                    'all_simple_paths_checked':len(all_routes),'number_of_optimal_paths':len(min_routes)}
    }
    (out/'图论专题_Python实际运行验证.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print('Python runtime:',sys.version.split()[0], '| NetworkX:',nx.__version__)
    print('问题1 MST 总长度: %.0f km' % val)
    print('问题1 MST 边:',sorted(canonical))
    print('问题1 252 个候选组合，%d 棵生成树；唯一最优：%s' % (len(feasible),ties==1))
    print('问题2 最短通行时间: %.0f h' % length)
    print('问题2 最短路径:', ' -> '.join(map(str,path)))
    print('问题2 简单路径独立穷举: %d 条' % len(all_routes))
    print('ALL TESTS PASSED')

if __name__=='__main__':main()

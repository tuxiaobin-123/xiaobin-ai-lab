# -*- coding: utf-8 -*-
"""Requires: pip install networkx matplotlib"""
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Case 1: MST, 6 towns, lengths in km
edges1 = [(1,2,14),(1,3,18),(2,3,13),(2,4,18),(2,5,16),
          (3,4,12),(3,5,16),(4,5,14),(4,6,19),(5,6,10)]
G1 = nx.Graph()
G1.add_weighted_edges_from(edges1)
T = nx.minimum_spanning_tree(G1, weight='weight', algorithm='kruskal')
cost = sum(d['weight'] for _,_,d in T.edges(data=True))
mst_edges = {tuple(sorted((u,v))) for u,v in T.edges()}
assert cost == 63
assert mst_edges == {(1,2),(2,3),(3,4),(4,5),(5,6)}
print('MST:', cost, 'km; edges:', sorted(mst_edges))

pos1 = nx.spring_layout(G1, seed=7)
plt.figure(figsize=(8,5))
nx.draw(G1, pos1, with_labels=True, node_color='lightblue', node_size=650)
nx.draw_networkx_edge_labels(G1,pos1, edge_labels=nx.get_edge_attributes(G1,'weight'))
nx.draw_networkx_edges(G1,pos1,edgelist=list(T.edges()),edge_color='red',width=3)
plt.title('Minimum Spanning Tree (63 km)')
plt.savefig('mst_python.png', dpi=180, bbox_inches='tight')
plt.close()

# Case 2: Dijkstra, disaster relief, hours
edges2 = [(0,1,4),(0,2,8),(1,2,3),(1,3,8),(2,4,1),
          (2,5,6),(3,4,2),(3,6,7),(3,7,4),(4,5,6),
          (5,7,2),(6,7,14),(6,8,9),(7,8,10)]
G2 = nx.Graph()
G2.add_weighted_edges_from(edges2)
path = nx.shortest_path(G2, source=0, target=8, weight='weight', method='dijkstra')
hours = nx.shortest_path_length(G2, source=0, target=8, weight='weight', method='dijkstra')
assert hours == 24 and path == [0,1,2,4,3,7,8]
print('Shortest:',hours,'h; path:',path)

pos2 = nx.spring_layout(G2, seed=9)
plt.figure(figsize=(9,5))
nx.draw(G2, pos2, with_labels=True, node_color='lightblue', node_size=650)
nx.draw_networkx_edge_labels(G2,pos2,edge_labels=nx.get_edge_attributes(G2,'weight'))
nx.draw_networkx_edges(G2,pos2,edgelist=list(zip(path,path[1:])),edge_color='red',width=3)
plt.title('Shortest Route (24 h)')
plt.savefig('shortest_python.png', dpi=180, bbox_inches='tight')
plt.close()
print('ALL ASSERTIONS PASSED')

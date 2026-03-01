#!/usr/bin/env python
# coding: utf-8

# In[7]:


import heapq

def extract(data):
    heurr = {}
    travv = {}

    for i in data:
        c = i.split()
        if len(c) < 2: 
            continue  

        heurr[c[0]] = c[1]
        travv[c[0]] = {}

        for j in range(2, len(c), 2):
            if j + 1 < len(c):  
                travv[c[0]][c[j]] = c[j + 1]
    
    return heurr, travv


def AStar(s, d, heuristic, tarv):
    emp = []
    heapq.heapify(emp)
    heapq.heappush(emp, (0, s))
    parent = {}
    parent[s] = None
    dist = {}
    dist[s] = 0
    while emp:
        curr = heapq.heappop(emp)[1]
        if curr == d:
            break
        for city in tarv[curr]:
            temp = dist[curr] + int(tarv[curr][city])
            if city not in dist or temp < dist[city]:
                dist[city] = temp
                tot_dist = int(heuristic[city]) + temp
                heapq.heappush(emp, (tot_dist, city))
                parent[city] = curr
    return parent, dist

data = open('input.txt', 'r')
heuristic, travv = extract(data)
s = input("Start Node: ")
d = input("Destination: ")
if (s and d in heuristic):
    path, distance1 = AStar(s, d, heuristic, travv)    
    child = d
    the_path = [d]
    
    while child != s:
        par1 = path[child]
        the_path.append(par1)
        child = par1
    if len(the_path) == 0:
        print('NO PATH FOUND')
    else:
        the_path.reverse()
        ans = ' --> '.join(the_path)
        print(f'''Path: {ans}
Total distance: {distance1[d]} km''')
else:
    print('NO PATH FOUND')


# In[ ]:





from collections import deque

import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        stazioni = DAO.get_stazioni()  # {id: Stazione}
        tratte = DAO.get_tratte_fino_a(year)

        for t in tratte:
            s1 = stazioni[t["id_stazione1"]]
            s2 = stazioni[t["id_stazione2"]]
            self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes(), key=lambda s: s.nome)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        print("BFS == iterativo:", set(a) == set(b))
        print("BFS == ricorsivo:", set(a) == set(c))

        return a

    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)
        return nodi

    def get_reachable_dfs_tree(self, start):
        tree = nx.dfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)
        return nodi

    def get_reachable_iterative(self, start):
        visitati = {start}
        da_visitare = deque([start])
        while da_visitare:
            nodo = da_visitare.popleft()
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
        visitati.remove(start)
        return list(visitati)

    def get_reachable_recursive(self, start):
        visitati = set()
        self._dfs(start, visitati)
        visitati.remove(start)
        return list(visitati)

    def _dfs(self, nodo, visitati):
        visitati.add(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs(vicino, visitati)
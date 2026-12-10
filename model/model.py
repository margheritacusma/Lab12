import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G= nx.Graph()

    def build_weighted_graph(self, anno: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        lista_magazzini= DAO.seleziona_magazzini(anno)
        lista_rotte= DAO.seleziona_rotta(anno)
        id_map= {}
        for m in lista_magazzini:
            id_map[m.id]=m

        for r in lista_rotte:
            u=id_map[r.id_magazzino1]
            v=id_map[r.id_magazzino2]
            distanza=r.distanza
            fattore_strada=r.tipo_strada
            if fattore_strada == 'autostrada':
                fattore = 1
            elif fattore_strada == 'statale':
                fattore = 1.5
            elif fattore_strada == 'sterrata':
                fattore = 2
            else:
                print('fattore strada non accettabile')
                continue
            peso= float(distanza)*fattore
            self.G.add_edge(u,v, weight= peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi= nx.get_edge_attributes(self.G,'weight').values()
        try:
            peso_min= min(pesi)
            peso_max= max(pesi)
        except ValueError:
            return None, None
        return peso_min, peso_max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori= 0
        maggiori= 0
        pesi= nx.get_edge_attributes(self.G, 'weight').values()
        for peso in pesi:
            if peso < soglia:
                minori += 1
            elif peso > soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def cerca_cammino_minimo_nx(self, soglia):
        G_filtrato= nx.Graph()
        for u, v, data in self.G.edges(data=True):
            if data['weight'] > soglia:
                G_filtrato.add_edge(u, v, weight=data['weight'])

        percorso_migliore= []
        peso_minimo= float('inf')

        for u in G_filtrato.nodes():
            distanza, percorsi= nx.single_source_dijkstra(G_filtrato, u, weight='weight')

            for v, path in percorsi.items():
                if len(path) >= 3:
                    if distanza[v] < peso_minimo:
                        peso_minimo = distanza[v]
                        percorso_migliore = path

        return percorso_migliore

    def cerca_cammino_minimo_ricorsione(self, soglia):
        self._percorso_migliore = []
        self._peso_minimo = float('inf')

        for nodo in self.G.nodes():
            self._ricorsione([nodo], 0, soglia)

        return self._percorso_migliore

    def _ricorsione(self, parziale, peso_corrente, soglia):
        if len(parziale) >= 3:
            if peso_corrente < self._peso_minimo:
                self._peso_minimo = peso_corrente
                self._percorso_migliore = list(parziale)

        if peso_corrente >= self._peso_minimo:
            return

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            peso_arco = self.G[ultimo][vicino]['weight']

            if peso_arco > soglia and vicino not in parziale:
                parziale.append(vicino)
                self._ricorsione(parziale, peso_corrente + peso_arco, soglia)
                parziale.pop()


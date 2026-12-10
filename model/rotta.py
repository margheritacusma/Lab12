from dataclasses import dataclass

@dataclass

class Rotta:
    id: int
    id_magazzino1: int
    id_magazzino2: int
    distanza: float
    tipo_strada: str
    durata: float
    anno: int

    def __str__(self):
        return f"{self.id_magazzino1}-{self.id_magazzino2}"

    def __repr__(self):
        return f"{self.id_magazzino1}-{self.id_magazzino2}"

    def __hash__(self):
        return hash((self.id, self.id_magazzino1, self.id_magazzino2))
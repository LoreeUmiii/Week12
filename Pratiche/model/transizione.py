from dataclasses import dataclass
# Non utilizzata in questa soluzione

@dataclass
class Transizione:
    id_fase_origine : int
    id_fase_destinazione : int
    tempo_max : int

    def __str__(self):
        return f"Origine: {self.id_fase_origine} ->  Dest: {self.id_fase_destinazione} - Tempo max: {self.tempo_max}"

    def __hash__(self):
        return hash(self.id_fase_origine)
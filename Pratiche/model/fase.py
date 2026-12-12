from dataclasses import dataclass

@dataclass
class Fase:
    id_fase: int
    nome: str

    def __str__(self):
        return f"{self.id_fase} - {self.nome}"

    def __hash__(self):
        return hash(self.id_fase)
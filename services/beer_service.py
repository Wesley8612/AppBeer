from typing import List, Optional
from AppBeerPy.models.beer import Beer

class BeerService:
    def __init__(self) -> None:
        # Lista central de cervejas
        self._cervejas: List[Beer] = []

        # Pré-cadastradas (por enquanto)
        self._cervejas.append(
            Beer("Baden", 6.5, 355, "artesanal", "IPA")
        )
        self._cervejas.append(
            Beer("Backer", 5.2, 600, "comum", "Pilsen")
        )

    def listar(self) -> List[Beer]:
        return self._cervejas

    def buscar_por_id(self, id_cerveja: int) -> Optional[Beer]:
        for cerveja in self._cervejas:
            if cerveja.id == id_cerveja:
                return cerveja
        return None

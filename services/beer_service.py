from typing import List, Optional

from AppBeerPy.models.beer import Beer


class BeerService:

    def __init__(self) -> None:
        # Lista central de cervejas
        self._beers: List[Beer] = []

        # Pré-cadastradas (por enquanto)
        self._beers.append(
            Beer("Baden", 6.5, 355, "artesanal", "IPA")
        )

        self._beers.append(
            Beer("Backer", 5.2, 600, "comum", "Pilsen")
        )

    def list_beers(self) -> List[Beer]:
        return self._beers

    def get_beer_by_id(self, beer_id: int) -> Optional[Beer]:

        for beer in self._beers:

            if beer.id == beer_id:
                return beer

        return None

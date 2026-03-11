class Allat:
    def __init__(self, nev_: str, faj_: str, eletkor_: int, elohely_: str, meret_: str):
        self.nev = nev_
        self.faj = faj_
        self.eletkor = eletkor_
        self.elohely = elohely_
        self.meret = meret_

    def __str__(self):
        return f"{self.nev} {self.faj} {self.eletkor} éves, élőhelye {self.elohely}"
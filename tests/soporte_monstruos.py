from main import Monstruo


class MonstruoPrueba(Monstruo):
    def __init__(self, nombre='Prueba', hp=100, ataque=1, defensa=0, oro=0, exp=0):
        super().__init__(nombre, hp, ataque, defensa, oro, exp)

    def habilidad_especial(self, heroe):
        heroe.vida -= max(1, self.ataque - heroe.defensa)

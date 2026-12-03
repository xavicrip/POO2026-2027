# uso de las clases jugador, pelota y raqueta
from jugador import jugador
from pelota import Pelota
from raqueta import Raqueta

# crear una pelota
pelota = Pelota("P01", "estandar", "amarillo", "nueva", 120)

# crear una raqueta
raqueta = Raqueta("R01", "Wilson", "wilson", 360, "carbono")

# crear un jugador
jugador1 = jugador("1101", "Ana", "fondo", "derecho")




pelota300 = Pelota("P01", "estandar", "amarillo", "nueva", 120)

# crear una raqueta
raqueta70 = Raqueta("R01", "Wilson", "wilson", 360, "carbono")

# crear un jugador
jugador40 = jugador("1102", "Ana", "fondo", "derecho")

print(jugador40.cambiarRaqueta(raqueta70))

print(jugador40.golpear_pelota(pelota300))







# mostrar los objetos
print(jugador1)
print(pelota)

# el jugador cambia de raqueta
print(jugador1.cambiarRaqueta(raqueta))
print(raqueta.cambiarGrip())

# el jugador se mueve y golpea la pelota
print(jugador1.mover("red"))
print(jugador1.golpear_pelota(pelota))
print(pelota.rebotar())

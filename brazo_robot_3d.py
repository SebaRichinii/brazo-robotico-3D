import math #importamos las funciones matematicas
import matplotlib.pyplot as plt #libreria para graficar 
from mpl_toolkits.mplot3d.axes3d import Axes3D  #soporte para graficos 3D


class Robot:

    def __init__(self, largo=10, altura_base=5):
        self.largo = largo
        self.altura_base = altura_base

        # angulos iniciales en radianes
        self.base = 0
        self.brazo = 0

    def grados(self, base_grados, brazo_grados):

        # convertimos de  grados a radianes
        self.base = math.radians(base_grados)
        self.brazo = math.radians(brazo_grados)

    def posicion(self):

        l = self.largo
        h = self.altura_base
        ba = self.base
        br = self.brazo

        # coordenadas del extremo del brazo 
        x = l * math.cos(br) * math.cos(ba)
        y = l * math.cos(br) * math.sin(ba)
        z = h + l * math.sin(br)

        return x, y, z

    def grafico(self):

        x, y, z = self.posicion()
        h = self.altura_base

        ventana = plt.figure(figsize=(8, 8)) #creamos una venta 8x8 donde se muestra el grafico 
        ax: Axes3D = ventana.add_subplot(111, projection='3d') #crea un grafico 3D

        #base vertical 
        ax.plot(
            [0, 0],
            [0, 0],
            [0, h],
            linewidth=5,
            color='black'
        )

        #brazo 
        ax.plot(
            [0, x],
            [0, y],
            [h, z],
            marker='o',
            markersize=8,
            linewidth=3,
            color='blue'
        )

        # punto rojo en la punta del brazo
        ax.scatter(x, y,z, color='red', s=100)
        ax.text(
            x,
            y,
            z,
            f"({x:.2f}, {y:.2f}, {z:.2f})",
            fontsize=9
        )
        # tamaño maximo del grafico
        limite = self.largo + self.altura_base

        # limites maximos del grafico
        ax.set_xlim(-limite, limite)
        ax.set_ylim(-limite, limite)
        ax.set_zlim(0, limite)

        # nombre de los ejes
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")

        # titulo de la ventana
        base_deg = math.degrees(self.base)
        brazo_deg = math.degrees(self.brazo)

        ax.set_title(
            f"Brazo robotico 3D\n"
            f"Base: {base_deg}° | Brazo: {brazo_deg}°"
        )
        # mantenmos la misma escala
        ax.set_box_aspect([1, 1, 1])
        #guarda automaticamente la imagen
        plt.savefig("brazo_robotico.png", dpi=300)
        # mostrar la ventana
        plt.show()


#programa principal

if __name__ == "__main__":

    robot = Robot(largo=8, altura_base=3)

    base_grados = float(input("Angulo base (0 a 360): "))
    brazo_grados = float(input("Angulo brazo (-90 a 90): "))

    robot.grados(base_grados, brazo_grados)

    x, y, z = robot.posicion()

    print("\nPosición final del extremo:")
    print(f"x = {x:.2f}") 
    print(f"y = {y:.2f}")
    print(f"z = {z:.2f}")

    robot.grafico()
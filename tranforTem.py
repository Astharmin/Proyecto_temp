import os
import time
import sys
from typing import Optional


class ConvertidorTemperatura:

    # Constantes de la clase
    TITULO = "🌡️ CONVERTIDOR DE TEMPERATURAS 🌡️"
    VERSION = "1.0.0"

    def __init__(self):
        self.historial = []

    @staticmethod
    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def celcius_to_fahrenheit(valor: float) -> float:
        return valor * 1.8 + 32

    @staticmethod
    def fahrenheit_to_celcius(valor: float) -> float:
        return (valor - 32) / 1.8

    def animacion_salida(self, vueltas: int = 2):
        """Animación mejorada para la salida"""
        mensajes = [
            "🔄 Procesando",
            "⚙️  Cerrando",
            "👋 Hasta pronto"
        ]

        for vuelta in range(vueltas):
            for i, mensaje in enumerate(mensajes):
                puntos = "." * ((i + vuelta) % 4)
                sys.stdout.write(f"\r{mensaje}{puntos:<4}")
                sys.stdout.flush()
                time.sleep(0.3)

        mensaje_final = "\n✨ ¡Gracias por usar el convertidor! ✨\n"
        mensaje_final += "╔════════════════════════════════╗\n"
        mensaje_final += "║  El que lo lee es muy gei 😉  ║\n"
        mensaje_final += "╚════════════════════════════════╝\n"

        sys.stdout.write(f"\r{mensaje_final}")
        sys.stdout.flush()

    def mostrar_historial(self):
        if not self.historial:
            print("\n📭 No hay conversiones en el historial")
            return

        print("\n📊 HISTORIAL DE CONVERSIONES:")
        print("═" * 40)
        for i, conversion in enumerate(self.historial[-5:], 1):  # Últimas 5
            print(f"{i}. {conversion}")
        print("═" * 40)

    def mostrar_titulo(self):
        self.clear()
        print("╔" + "═" * 50 + "╗")
        print(f"║{self.TITULO.center(50)}║")
        print(f"║{'Versión ' + self.VERSION.center(48)}║")
        print("╚" + "═" * 50 + "╝")
        print()

    def mostrar_menu(self) -> int:
        print("🔹 MENÚ PRINCIPAL:")
        print("╔════════════════════════════════════╗")
        print("║  1. 🌡️  Celsius → Fahrenheit       ║")
        print("║  2. 🌡️  Fahrenheit → Celsius       ║")
        print("║  3. 📊 Ver historial                ║")
        print("║  4. ❌ Salir                        ║")
        print("╚════════════════════════════════════╝")
        print()

        while True:
            try:
                op = int(input("👉 Selecciona una opción (1-4): "))
                if 1 <= op <= 4:
                    return op
                else:
                    print("❌ Opción inválida. Intenta de nuevo.")
            except ValueError:
                print("❌ Por favor, ingresa un número válido.")

    def obtener_valor(self, mensaje: str) -> Optional[float]:
        while True:
            try:
                valor = input(mensaje)
                if valor.lower() == 'c':  # Opción para cancelar
                    return None
                return float(valor)
            except ValueError:
                print("❌ Valor inválido. Ingresa un número (ej: 25.5)")

    def realizar_conversion(self, tipo: int):
        if tipo == 1:
            valor = self.obtener_valor("🌡️  Valor en Celsius: ")
            if valor is not None:
                resultado = self.celcius_to_fahrenheit(valor)
                print("\n" + "═" * 40)
                print(f"✅ {valor:.2f}°C = {resultado:.2f}°F")
                print("═" * 40)
                self.historial.append(f"{valor:.2f}°C → {resultado:.2f}°F")
        else:
            valor = self.obtener_valor("🌡️  Valor en Fahrenheit: ")
            if valor is not None:
                resultado = self.fahrenheit_to_celcius(valor)
                print("\n" + "═" * 40)
                print(f"✅ {valor:.2f}°F = {resultado:.2f}°C")
                print("═" * 40)
                self.historial.append(f"{valor:.2f}°F → {resultado:.2f}°C")

    def ejecutar(self):
        while True:
            self.mostrar_titulo()
            opcion = self.mostrar_menu()

            if opcion == 1 or opcion == 2:
                self.clear()
                self.mostrar_titulo()
                self.realizar_conversion(opcion)

                print("\n" + "─" * 40)
                continuar = input("🔄 ¿Realizar otra conversión? (s/n): ").lower()
                if continuar != 's':
                    self.animacion_salida()
                    break

            elif opcion == 3:
                self.clear()
                self.mostrar_titulo()
                self.mostrar_historial()
                input("\n📌 Presiona Enter para continuar...")

            elif opcion == 4:
                self.animacion_salida()
                break


def main():
    try:
        app = ConvertidorTemperatura()
        app.ejecutar()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrumpido por el usuario. ¡Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("Por favor, reinicia el programa.")


if __name__ == "__main__":
    main()
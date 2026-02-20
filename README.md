# 🌡️ Proyect_Temp: El Convertidor de Temperaturas troll

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![Versión](https://img.shields.io/badge/Versión-1.5.0-green.svg)
![Estado](https://img.shields.io/badge/Estado-Estables%20🌡️-brightgreen.svg)

## 🔥 ¿Qué es Proyect_Temp?

**Proyect_Temp** no es un simple conversor de temperaturas... ¡es una experiencia interactiva! Este programa en Python te permite convertir entre Celsius y Fahrenheit mientras disfrutas de una interfaz colorida, animaciones divertidas y un secreto muy especial al final.

> *"Porque convertir temperaturas también puede ser divertido"*

## ✨ Características que lo hacen Único

### 🌡️ **Conversiones Precisas**
- ✅ Celsius → Fahrenheit (con fórmula exacta: °F = °C × 1.8 + 32)
- ✅ Fahrenheit → Celsius (con fórmula exacta: °C = (°F - 32) / 1.8)
- ✅ Soporte para números decimales (¡conversiones de precisión!)

### 🎨 **Interfaz Atractiva**
- ✅ Diseño con bordes y emojis para una experiencia visual agradable
- ✅ Menú interactivo con opciones numeradas
- ✅ Animaciones de procesamiento y salida

### 📊 **Historial de Conversiones**
- ✅ Guarda automáticamente las últimas 5 conversiones
- ✅ Muestra el historial cuando lo necesites
- ✅ Formato claro: `25.00°C → 77.00°F`

### 🎭 **Sorpresa Final**
- ✅ Animación de salida con efecto de carga
- ✅ Mensaje secreto (¡descúbrelo tú mismo!)
- ✅ Interrupción segura con Ctrl+C

## 🎮 Cómo Usarlo

### 🚀 **Ejecución Rápida**
```bash
python proyect_temp.py
```

### 📋 **Menú Principal**
```
╔════════════════════════════════════╗
║  1. 🌡️ Celsius → Fahrenheit         ║
║  2. 🌡️ Fahrenheit → Celsius         ║
║  3. 📊 Ver historial               ║
║  4. ❌ Salir                       ║
╚════════════════════════════════════╝
```

### 💡 **Ejemplo de Uso**
```
👉 Selecciona una opción (1-4): 1
🌡️  Valor en Celsius: 25

════════════════════════════════════
✅ 25.00°C = 77.00°F
════════════════════════════════════

🔄 ¿Realizar otra conversión? (s/n): 
```

## 🏗️ Estructura del Proyecto

```
Proyect_Temp/
│
├── 🌡️ proyect_temp.py              # El mago de las temperaturas
├── 📋 README.md                     # Esta documentación épica
└── ⚖️ LICENSE                       # Licencia MIT
```

## 🎯 Capturas de Pantalla (Modo Texto)

### 🖥️ **Pantalla de Inicio**
```
╔══════════════════════════════════════════════╗
║         🌡️ CONVERTIDOR DE TEMPERATURAS 🌡️        ║
║                  Versión 1.5.0                  ║
╚══════════════════════════════════════════════╝
```

### 📊 **Historial de Conversiones**
```
📊 HISTORIAL DE CONVERSIONES:
════════════════════════════════════
1. 25.00°C → 77.00°F
2. 98.60°F → 37.00°C
3. 0.00°C → 32.00°F
4. 100.00°C → 212.00°F
5. -40.00°C → -40.00°F
════════════════════════════════════
```

## 🔧 Requisitos Técnicos

- **Python**: Versión 3.6 o superior
- **Dependencias**: ¡Ninguna! Solo Python puro
- **Sistemas Operativos**: Windows, Linux, macOS (con soporte para caracteres Unicode)

## 🚀 Instalación

```bash
# 1. Clona el repositorio
git clone https://github.com/Astharmin/Proyect_Temp.git
cd Proyect_Temp

# 2. ¡Ejecuta directamente!
python proyect_temp.py
```

## 🎨 Personalización

¿Quieres modificar algo? El código está diseñado para ser fácilmente modificable:

### **Ajustar la velocidad de animación:**
```python
# Modifica el tiempo de espera (actualmente 0.5 segundos)
time.sleep(0.5)  # Cambia a 0.3 para más rápido, 0.8 para más lento
```

### **Aumentar el historial:**
```python
# Cambia el 5 por el número que desees
for i, conversion in enumerate(self.historial[-5:], 1):
```

## 🤔 ¿Por qué Proyect_Temp?

- ✅ **100% Python puro**: Sin dependencias externas
- ✅ **Código limpio y comentado**: Ideal para aprender
- ✅ **Manejo de errores robusto**: Atrapa entradas inválidas
- ✅ **Interrupción segura**: Ctrl+C no deja el terminal desordenado

## 🧠 Conceptos de Programación que Aprenderás

- 📦 **Programación Orientada a Objetos (POO)**: Clases, métodos estáticos
- 🔄 **Bucles y control de flujo**: while, if-elif-else
- 📊 **Manejo de listas**: Historial de conversiones
- ⚠️ **Manejo de excepciones**: try-except para entradas inválidas
- ⌨️ **Interacción con usuario**: input() y validación
- 🎨 **Formato de salida**: Diseño con caracteres especiales

## 🤝 Contribuciones

¿Tienes ideas para hacer Proyect_Temp aún más divertido?

1. 🍴 **Fork** el repositorio
2. 🌿 Crea tu rama (`git checkout -b feature/NuevaCaracteristica`)
3. ✏️ Haz tus cambios
4. 📤 Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. 🔃 Abre un Pull Request

## 📜 Licencia

Este proyecto está bajo la **Licencia MIT**. Básicamente: úsalo, modifícalo, compártelo, pero no me culpes si te congelas o te quemas usando las conversiones 😉

## ✨ Autor

**Astharmin** - El que convierte código en calor (y a veces en frío)

---

⭐ **¿Te gustó Proyect_Temp? ¡Dale una estrella al repositorio para que no se enfríe!** ⭐

**Dato curioso**: -40° es el único punto donde Celsius y Fahrenheit coinciden. ¡Pruébalo en el convertidor!

---

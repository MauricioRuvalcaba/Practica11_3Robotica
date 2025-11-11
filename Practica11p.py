# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 13:38:38 2025

@author: maury
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Oct 28 23:09:24 2025

@author: maury
"""
import cv2
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import serial
import json

lista_humedad = []
lista_temperatura = []
lista_potenciometro = []
lista_distancia = []
puerto = serial.Serial("COM3",115200)

plt.ion()


while True:
    try:
        linea = puerto.readline().decode().strip()
        if not linea:
            continue
        
        objeto = json.loads(linea)
        print(objeto)
        
        # Extraer valores
        humedad = objeto["Humedad"]
        temperatura = objeto["temperatura"]
        potenciometro = objeto["Potenciometro"]
        distancia = objeto["distancia"]
        
      
        
        # Guardar en listas (máximo 5 datos)
        lista_humedad.append(humedad)
        lista_temperatura.append(temperatura)
        lista_potenciometro.append(potenciometro)
        lista_distancia.append(distancia)
        
        
        if len(lista_humedad) > 5:
           lista_humedad.pop(0)
           lista_temperatura.pop(0)
           lista_potenciometro.pop(0)
           lista_distancia.pop(0)
           
           
       # Crear figura con 4 subplots
        fig, graf = plt.subplots(figsize=(6, 6))  
        
        
        # GRÁFICA 1: Humedad - Barras
        ax = graf[0, 0]
        grafico = ax.bar(range(len(lista_humedad)), lista_humedad, color='blue', alpha=0.7)
        ax.set_ylim(0, 100)
        for _grafico, _lista in zip(grafico, lista_humedad):
            ax.text(_grafico.get_x() + _grafico.get_width()/2,
                    _lista + 1,
                    f'{_lista:.1f}', ha='center', va='bottom', fontsize='10', color='black')
        ax.set_title('Humedad (%)', fontweight='bold')
        #$ax.set_xlabel('Muestras')
        ax.set_ylabel('Humedad (%)')
        ax.grid(True, alpha=0.3)
        
        
        
       # GRÁFICA 2: Temperatura - LÍNEA
        bx = graf[0, 1]
        bx.plot(range(len(lista_temperatura)), lista_temperatura, 'o-', 
                color='red', linewidth=2, markersize=8, label='Temperatura')
        for i, val in enumerate(lista_temperatura):
            bx.text(i, val + 0.2, f'{val:.1f}°C', ha='center', va='bottom', 
                   fontsize='6', color='red', fontweight='bold')
        bx.set_ylim(20, 35)
        bx.set_title('Temperatura (°C) - LÍNEA', fontweight='bold', fontsize=11)
        #bx.set_xlabel('Muestras')
        bx.set_ylabel('Temperatura (°C)')
        bx.grid(True, alpha=0.3)
        bx.legend()
                
        
        
        # GRÁFICA 3: Potenciómetro - Pastel
        cx = graf[1, 0]
        pot_restante = 410 - potenciometro if potenciometro < 410 else 0
        cx.pie([potenciometro, pot_restante],
               labels=[f"Pot: {potenciometro:.1f}%", "Restante"],
               autopct="%1.1f%%", colors=['green', 'lightgreen'])
        cx.set_title('Potenciómetro (%)', fontweight='bold')
        
        
        
        # GRÁFICA 4: Distancia - ÁREA
        dx = graf[1, 1]
        dx.fill_between(range(len(lista_distancia)), lista_distancia, 
                       alpha=0.6, color='purple', label='Distancia')
        dx.plot(range(len(lista_distancia)), lista_distancia, 
               'o-', color='darkviolet', linewidth=2, markersize=6)
        
        # Mostrar valores
        for i, val in enumerate(lista_distancia):
            dx.text(i, val + 2, f'{val:.1f}cm', ha='center', va='bottom', 
                   fontsize='9', color='darkviolet', fontweight='bold')
        
        dx.set_ylim(0, 100)
        dx.set_title('Distancia (cm) - ÁREA', fontweight='bold', fontsize=11)
        #dx.set_xlabel('Muestras')
        dx.set_ylabel('Distancia (cm)')
        dx.grid(True, alpha=0.3)
        dx.legend()
        
        # Dibujar y mostrar con OpenCV
        fig.canvas.draw()
        img = np.array(fig.canvas.buffer_rgba())
        img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        cv2.imshow('Monitoreo de 4 Sensores', img)
        
        plt.close(fig)
        
        
        # Salir con 'q'
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
        
    except json.JSONDecodeError:
        print("Error decodificando JSON")
    except Exception as e:
        print('Error:', e)
        break
        
puerto.close()
cv2.destroyAllWindows()
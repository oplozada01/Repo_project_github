# ============================================================
# Barras apiladas colindantes con anchos distintos y etiquetas visibles
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
# 1️⃣ Datos base
# ------------------------------

anchos = [00.11,00.27,00.19,00.43]

categorias = ["Vigo",	"Trigo",	"Hari"]
niveles = ["Panes","Dulces","Bebidas"]

valores = np.array([

[24.39, 36.59, 39.02],
[33.33, 16.67, 50.00],
[48.61, 16.67, 34.72]
   ])

anchos = [23.70, 34.68,	41.62]

# ------------------------------
# 2️⃣ Definir anchos distintos y posiciones colindantes sin solapamiento
# ------------------------------


# Posiciones X centradas para que las barras sean colindantes
x = [anchos[0]/2]
for i in range(1, len(anchos)):
    
    pos = x[i-1] + (anchos[i-1]/2) + (anchos[i]/2)
    x.append(pos)
x = np.array(x)

# ------------------------------
# 3️⃣ Colores y estilo
# ------------------------------
colores = ["#175BC9", "#3EBD5C", "#EE7010", "#6A43EB"]

plt.figure(figsize=(10,6))
plt.style.use('seaborn-v0_8-whitegrid')

# ------------------------------
# 4️⃣ Graficar barras apiladas y etiquetas internas
# ------------------------------
for i in range(len(categorias)):
    base = 0
    for j in range(len(niveles)):
        altura = valores[i, j]
        plt.bar(
            x[i],
            altura,
            width=anchos[i],
            bottom=base,
            color=colores[j],
            edgecolor='black',
            label=niveles[j] if i == 0 else ""
        )
        # --- Etiqueta centrada ---
        plt.text(
            x[i],
            base + altura / 2,        # posición vertical centrada en el bloque
            f"{altura}",               # texto con el valor
            ha='center', va='center',
            fontsize=9, color='white', fontweight='bold'
        )
        base += altura

# ------------------------------
# 5️⃣ Ejes y formato
# ------------------------------
plt.xticks(x, categorias, fontsize=11)
plt.xlabel('Empresas', fontsize=12)
plt.ylabel('Valor acumulado', fontsize=12)
plt.title('Barras apiladas colindantes con etiquetas internas', fontsize=14, weight='bold')
plt.legend(title='Niveles', fontsize=10, title_fontsize=11, loc='upper left', bbox_to_anchor=(1,1))
plt.tight_layout()
plt.show()

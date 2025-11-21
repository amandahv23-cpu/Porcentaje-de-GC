import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import streamlit as st

Files = ["Files\\Bacillus subtilis.txt","Files\\Borreliella burgdorferi.txt", "Files\\Clostridium botulinum.txt", "Files\\Corynebacterium diphtheriae.txt", "Files\\Escherichia coli.txt", "Files\\Mycobacterium tuberculosis.txt", "Files\\Mycoplasmoides genitalium.txt", "Files\\Pseudomonas aeruginosa.txt", "Files\\Salmonella enterica.txt"]
ListaCG = []
Listanombres = []
for secuencia in Files:
    gen = pd.read_fwf(secuencia, header=None)[0].str.cat()
    gen = gen.replace("\n", "").replace(" ", "").upper()
    long_gen = len(gen)
    Cantidad_G = gen.count("G")
    Cantidad_C = gen.count("C")
    Porcentaje_CG = round(((Cantidad_G + Cantidad_C)/long_gen)*100, 2)
    print(f"Para la secuencia {secuencia} el porcentaje de CG es {Porcentaje_CG}\n")

    ListaCG.append(Porcentaje_CG)
    Listanombres.append(secuencia)

tabla_gc = pd.DataFrame({
    "Secuencia": Listanombres,
    "%GC": ListaCG
})

tabla_gc["Secuencia"] = tabla_gc["Secuencia"].replace({
    "Files\\Bacillus subtilis.txt": "B. subtilis",
    "Files\\Borreliella burgdorferi.txt": "B. burgdorferi",
    "Files\\Clostridium botulinum.txt": "C. botulinum",
    "Files\\Corynebacterium diphtheriae.txt": "C. diphteriae",
    "Files\\Escherichia coli.txt": "E. coli",
    "Files\\Mycobacterium tuberculosis.txt": "M. tuberculosis",
    "Files\\Mycoplasmoides genitalium.txt": "M. genitalium",
    "Files\\Pseudomonas aeruginosa.txt": "P. aeruginosa",
    "Files\\Salmonella enterica.txt": "S. enterica"
})

#print(tabla_gc)

plt.barh(tabla_gc["Secuencia"], tabla_gc["%GC"], color = "#8769BF")
plt.title("Porcentaje de GC")

#plt.show()


#Dashboard
st.set_page_config(page_title = "Análisis de GC", page_icon = "like:", layout = "wide", initial_sidebar_state = "collapsed" )

st.title("Proteomica")

st.pyplot(fig)

import pandas as pd
import streamlit as st

#Importación del cliente de OpenAI
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


#Calculo de %GC

Files = ["Files\\Staphylococcus hominis.txt","Files\\Klebsiella pneumoniae.txt","Files\\Helicobacter pylori.txt","Files\\Lactobacillus acidophilus.txt","Files\\Actinobacillus pleuropneumoniae.txt","Files\\Bacillus subtilis.txt","Files\\Borreliella burgdorferi.txt", "Files\\Clostridium botulinum.txt", "Files\\Corynebacterium diphtheriae.txt", "Files\\Escherichia coli.txt", "Files\\Mycobacterium tuberculosis.txt", "Files\\Mycoplasmoides genitalium.txt", "Files\\Pseudomonas aeruginosa.txt", "Files\\Salmonella enterica.txt"]
ListaCG = []
Listanombres = []
for secuencia in Files:
    gen = pd.read_fwf(secuencia, header=None)[0].str.cat()
    gen = gen.replace("\n", "").replace(" ", "").upper()
    long_gen = len(gen)
    Cantidad_G = gen.count("G")
    Cantidad_C = gen.count("C")
    Porcentaje_CG = round(((Cantidad_G + Cantidad_C)/long_gen)*100, 2)
    ListaCG.append(Porcentaje_CG)
    Listanombres.append(secuencia)

#Tabla

tabla_gc = pd.DataFrame({
    "Secuencia": Listanombres,
    "%GC": ListaCG
})

tabla_gc["%GC"] = tabla_gc["%GC"].round(2)

tabla_gc["Secuencia"] = tabla_gc["Secuencia"].replace({
    "Files\\Staphylococcus hominis.txt": "S. hominis",
    "Files\\Klebsiella pneumoniae.txt": "K. pneumoniae",
    "Files\\Helicobacter pylori.txt": "H. pylori",
    "Files\\Lactobacillus acidophilus.txt": "L. acidophilus",
    "Files\\Actinobacillus pleuropneumoniae.txt": "A. pleuropneumoniae",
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

#Tablas ordenadas

tabla_gc_sorted = tabla_gc.sort_values("%GC", ascending=False)
tabla_gc_sorted_ascending = tabla_gc.sort_values("%GC", ascending=True)


#Analiza el MO con mayor y menor %GC

max_row = tabla_gc.loc[tabla_gc["%GC"].idxmax()]
min_row = tabla_gc.loc[tabla_gc["%GC"].idxmin()]

#Llamada al OpenAI
#print(tabla_gc)
#pasar los datos a un string
tabla_texto = tabla_gc.to_string(index=False)
#print(tabla_texto)
#Prompt que va a utilizar para el modelo
prompt = f"""
Analiza esta tabla de porcentajes de GC:

{tabla_texto}

Indica claramente:
1. El organismo con MAYOR porcentaje de GC.
2. El organismo con MENOR porcentaje de GC.
3. Explica en una frase muy corta por qué puede ser relevante.
"""
### Llamada al modelo GPT (gpt-4o-mini recomendado)
respuesta_ai = client.responses.create(
    model="gpt-4o-mini",
    input=prompt
)

###Extraemos texto de la respuesta correctamente
texto_ai = respuesta_ai.output[0].content[0].text

#Dashboard

    #Titulo

st.set_page_config(page_title = "Análisis de GC", page_icon = "like:", layout = "wide", initial_sidebar_state = "collapsed" )
st.title("Análisis de %GC")

    #Sidebar

st.sidebar.title("Más información sobre el análisis de %GC:")
rd= st.sidebar.radio("Observaciones", ("No","Sí"))
sb= st.sidebar.selectbox("Imágenes ilustrativas", ("Seleccione imagen", "Calculo de %GC", "ADN y enlaces entre bases nitrogenadas","Enlace entre Guanina y Citocina"))

    #Display en columnas

col1, col2 = st.columns(2)
col1, col2 = st.columns([2,2])

with col1:
    #Grafico de barras
    tabla_gc_plot = tabla_gc_sorted.set_index("Secuencia") #categórica = Secuencia
    st.subheader("Gráfico de %GC")
    st.bar_chart(tabla_gc_plot["%GC"], horizontal=True, sort="%GC", height=500)
    if rd == "Sí":
        with st.expander("¿Cuál organismo tiene la mayor cantidad de %GC"):
            st.text(max_row["Secuencia"])
        with st.expander("¿Cuál organismo tiene la menor cantidad de %GC"):
            st.text(min_row["Secuencia"])
        with st.expander("¿Cuál es el promedio de %GC de estos organismos"):
            Promedio_GC = sum(ListaCG) / len(ListaCG)
            st.text(round(Promedio_GC, 2))
        with st.expander("¿Qué puede significar el %GC desde una perspectiva fenotípica"):
            st.text("Las diferencias en el porcentaje de GC pueden traducirse en variaciones fenotípicas a través de mecanismos biológicos indirectos. Un mayor contenido de GC confiere mayor estabilidad al ADN y ARN debido a los tres enlaces de hidrógeno entre bases G-C, lo que puede influir en la estructura de la cromatina, la eficiencia de la transcripción y la expresión génica. Fenotípicamente, esto puede manifestarse como diferencias en la estabilidad de proteínas y la manera en que un organismo reacciona a factores externos como temperatura, salidad o patógenos. Así, el %GC actúa como un factor modulador que, a través de su impacto en la estructura genómica y la expresión génica, contribuye a la diversidad fenotípica.")
    else:
        st.text("")

with col2:
    st.table(tabla_gc_sorted_ascending.style.format({"%GC": "{:.2f}"}))
    if rd == "Sí":
    ### Mostrar la respuesta del modelo en el dashboard
        st.subheader("Análisis generado por OpenAI")
        st.info(texto_ai)
    if sb == "Seleccione imagen":
        st.text("")
    if sb == "Calculo de %GC":
        st.image("Calculo.png", width = 500)
    if sb == "ADN y enlaces entre bases nitrogenadas":
        st.image("Genes.png", width = 500)
    if sb == "Enlace entre Guanina y Citocina":
        st.image("GC.png", width = 500)

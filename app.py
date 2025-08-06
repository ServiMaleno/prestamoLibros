import streamlit as st
import pandas as pd
from datetime import datetime

# Inicializar datos si no existe el archivo
try:
    df = pd.read_csv("prestamos.csv")
except FileNotFoundError:
    df = pd.DataFrame(columns=["Nombre", "Libro", "Fecha", "Hora"])
    df.to_csv("prestamos.csv", index=False)

st.title("📚 Sistema de Préstamo de Libros")

st.write("Por favor completa el siguiente formulario para registrar el préstamo.")

nombre = st.text_input("Nombre del solicitante")
libro = st.text_input("Nombre del libro a prestar")

if st.button("Registrar préstamo"):
    if nombre and libro:
        fecha_actual = datetime.now().strftime("%Y-%m-%d")
        hora_actual = datetime.now().strftime("%H:%M:%S")

        nuevo = pd.DataFrame([[nombre, libro, fecha_actual, hora_actual]],
                             columns=["Nombre", "Libro", "Fecha", "Hora"])

        df = pd.concat([df, nuevo], ignore_index=True)
        df.to_csv("prestamos.csv", index=False)

        st.success("📖 Préstamo registrado exitosamente")
    else:
        st.warning("Por favor completa todos los campos.")
        
if st.button("Descargar CSV"):
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Descargar CSV",
        data=csv,
        file_name='prestamos.csv',
        mime='text/csv'
    )
st.subheader("📋 Historial de Préstamos")

st.dataframe(df)

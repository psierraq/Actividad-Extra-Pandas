import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("input/peliculas.csv")
print(df)


df1 = df[["titulo", "genero", "calificacion", "anio"]].copy()
df1["clasica"] = df1["anio"] < 1995

def clasificar(nota):
    if nota > 8.5:
        return "Excelente"
    elif nota >= 7.0:
        return "Buena"
    elif nota >= 5.0:
        return "Regular"
    elif nota >= 3.0:
        return "Mala"
    else:
        return "Pésima"

df1["apreciacion"] = df1["calificacion"].apply(clasificar)


df_final = df1[["titulo", "genero", "calificacion", "clasica", "apreciacion"]]
print(df_final)
df_final.to_csv("peliculas_procesadas.csv", index=False)


promedios = df1.groupby("genero")["calificacion"].mean()
cantidades = df1.groupby("genero").size()


resumen = pd.DataFrame({
    "promedio_calificacion": promedios,
    "cantidad_peliculas": cantidades
})

print(resumen)

promedios.plot.bar(x="genero",figsize=(10,10),color='red',title="Calificacion por genero").get_figure().savefig("output/generosCalificaciones.png")
plt.close()

cantidades.plot.bar(x="genero",figsize=(10,10),color='blue',title="Cantidad por genero").get_figure().savefig("output/generosCantidad.png")
plt.close()
import pandas as pd
import numpy as np

df = pd.read_csv("peliculas.csv")

pd.DataFrame(df)

df["clasica"] = df["anio"] < 1995

df["apreciacion"] = np.where(
    df["calificacion"] > 8.5,
    "Excelente",
    np.where(
        (df["calificacion"] <= 8.5) & (df["calificacion"] > 7.0),
        "Buena",
        np.where(
            (df["calificacion"] <= 7.0) & (df["calificacion"] > 5.0),
            "Regular",
            np.where(
                (df["calificacion"] <= 5.0) & (df["calificacion"] > 3.0),
                "Mala",
                np.where(
                    (df["calificacion"] <= 3.0) & (df["calificacion"] > 0.0),
                    "Pésima",
                    "nose jsjsjsjsjsj"
                )
            )
        )
    )
)

df[["titulo", "genero", "calificacion", "clasica", "apreciacion"]].to_csv("resultado1.csv")

nueva_tabla = pd.DataFrame()

nueva_tabla["promedio"] = df.groupby("genero")["calificacion"].mean()
nueva_tabla["cantidad de peliculas"] = df.groupby("genero").size()

nueva_tabla = nueva_tabla.reset_index()
nueva_tabla.to_excel("resultado2.xlsx", index=False)

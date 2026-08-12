import polars as pl



df = pl.read_csv("delegacias_rj_powerbi - Copia.csv", separator=";")

df_sem_flag = df.drop("flag")

df_sem_flag.write_csv("delegacias_rj_powerbi_sem_flag.csv")

print(df_sem_flag)
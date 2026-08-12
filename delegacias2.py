import polars as pl


df = pl.read_csv("delegacias_rj_powerbi_sem_flag.csv")

# Calcular Q1 (percentil 25%) e Q3 (percentil 75%)
q1 = df["roubo_veiculo"].quantile(0.25)
q3 = df["roubo_veiculo"].quantile(0.75)

# Criar a coluna flag com a lógica do boxplot
df = df.with_columns(
    pl.when(pl.col("roubo_veiculo") < q1)
    .then(pl.lit("menos"))
    .when(pl.col("roubo_veiculo") > q3)
    .then(pl.lit("mais"))
    .otherwise(pl.lit("medio"))
    .alias("flag")
)

df.write_excel("delegacias_rj_powerbi_com_novo_flag.xlsx")

print(df)
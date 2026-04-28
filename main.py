import pandas as pd

# 1. Cargar datos
df = pd.read_csv("data/call_center_data.csv")

# 2. Limpieza básica
df.dropna(inplace=True)

# 3. KPIs importantes

# Promedio de duración de llamadas
avg_duration = df["call_duration_sec"].mean()

# Satisfacción promedio
avg_satisfaction = df["customer_satisfaction"].mean()

# Llamadas por agente
calls_per_agent = df["agent"].value_counts()

# Problemas más comunes
top_issues = df["issue_type"].value_counts()

# Estados de llamadas
status_counts = df["status"].value_counts()

# 4. Automatización de reporte en Excel
with pd.ExcelWriter("reports/reporte.xlsx") as writer:
    df.head(100).to_excel(writer, sheet_name="Sample Data", index=False)
    
    calls_per_agent.to_frame().to_excel(writer, sheet_name="Calls per Agent")
    top_issues.to_frame().to_excel(writer, sheet_name="Top Issues")
    status_counts.to_frame().to_excel(writer, sheet_name="Status")

# 5. Insights automáticos
print("📊 RESULTADOS:")
print(f"Duración promedio: {avg_duration:.2f} segundos")
print(f"Satisfacción promedio: {avg_satisfaction:.2f}")

print("\n🔝 Top problemas:")
print(top_issues.head())

print("\n📞 Agentes con más llamadas:")
print(calls_per_agent.head())
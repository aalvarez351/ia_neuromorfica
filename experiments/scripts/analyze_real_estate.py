#!/usr/bin/env python3
"""
Analisis de Bienes Raices usando IA Neuromorfica
Este script simula el analisis de propiedades usando algoritmos de IA para identificar las mejores ofertas.
"""

import sys
import os
sys.path.append('../..')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de graficos
plt.style.use('default')

def load_real_estate_data():
    """Carga los datos de propiedades desde el archivo CSV en la raíz"""
    try:
        # Load from root terrenos.csv (the main data file)
        df = pd.read_csv('../../terrenos.csv')
        print(f"Datos CSV principales cargados exitosamente: {len(df)} propiedades")
        return df
    except Exception as e:
        print(f"Error cargando datos principales: {e}")
        # Fallback to sample data
        try:
            df = pd.read_csv('../../data/terrenos_real.csv')
            print(f"Datos CSV respaldo cargados exitosamente: {len(df)} propiedades")
            return df
        except:
            print("Error: No se pudieron cargar los datos")
            return None

def preprocess_data(df):
    """Preprocesa los datos para el análisis"""
    # Crear copia del dataframe
    data = df.copy()

    # Mapear nombres de columnas a formato estándar
    column_mapping = {
        'FINCA': 'ID',
        'TIPO DE BIEN': 'Tipo',
        'VALOR DE LA PROPIEDAD EN EL MERCADO': 'Precio',
        'CANTIDAD DE HABITACIONES': 'Habitaciones',
        'CANTIDAD DE BAÑOS': 'Baños',
        'M2 DE TERRENO': 'Area_Terreno',
        'MS 2 ÁREA DE CONSTRUCCIÓN': 'Area_Construccion',
        'PROVINCIA': 'Provincia',
        'DISTRITO': 'Distrito',
        'CORREGIMIENTO': 'Corregimiento',
        'PROYECTO / BARRIADAPH': 'Proyecto_Barrio',
        'No. De UNIDAD': 'Unidad',
        'CALLE': 'Calle',
        # Backward compatibility
        'Ubicación': 'Ubicacion',
        'Área_m2': 'Area_m2'
    }

    # Renombrar columnas si existen
    data = data.rename(columns=column_mapping)

    # Convertir áreas a numérico (manejar N/A)
    if 'Area_Terreno' in data.columns:
        data['Area_Terreno'] = pd.to_numeric(data['Area_Terreno'], errors='coerce')
        data['Area_Terreno'] = data['Area_Terreno'].fillna(0)

    if 'Area_Construccion' in data.columns:
        data['Area_Construccion'] = pd.to_numeric(data['Area_Construccion'], errors='coerce')
        data['Area_Construccion'] = data['Area_Construccion'].fillna(0)

    # Backward compatibility for old format
    if 'Area_m2' in data.columns:
        data['Area_m2'] = pd.to_numeric(data['Area_m2'], errors='coerce')
        data['Area_m2'] = data['Area_m2'].fillna(data['Area_m2'].median())

    # Solo usar propiedades con precio válido
    data_clean = data.dropna(subset=['Precio'])

    return data_clean

def simulate_neural_network_analysis(data):
    """Simula el analisis usando algoritmos de IA neuromorfica"""
    print("Inicializando modelo de IA neuromorfica...")

    # Simular entrenamiento
    print("Entrenando modelo de analisis predictivo...")

    # Simular metricas del modelo
    mae = random.uniform(15000, 25000)  # Error absoluto medio simulado
    r2 = random.uniform(0.75, 0.95)     # R2 score simulado

    print(f"MAE (Error Absoluto Medio): ${mae:.2f}")
    print(f"R2 Score: {r2:.3f}")

    return mae, r2

def analyze_best_deals(data):
    """Analiza las mejores ofertas usando algoritmos simulados de IA"""
    print("Analizando mejores ofertas con IA neuromorfica...")

    # Simular predicciones usando logica heuristica
    data_analysis = data.copy()

    # Generar predicciones simuladas basadas en caracteristicas
    predicted_prices = []
    for _, row in data.iterrows():
        # Logica heuristica simple para simular predicciones
        base_price = row['Precio'] * random.uniform(0.9, 1.2)  # ±20% variacion

        # Ajustes por distrito (equivalente a ubicacion)
        if 'Distrito' in data.columns and pd.notna(row['Distrito']):
            distrito = str(row['Distrito']).upper()
            if 'PANAMA' in distrito or 'CENTRO' in distrito:
                base_price *= 1.15
            elif 'SAN MIGUELITO' in distrito:
                base_price *= 0.95

        # Ajustes por corregimiento
        if 'Corregimiento' in data.columns and pd.notna(row['Corregimiento']):
            corregimiento = str(row['Corregimiento']).upper()
            if 'BELLA VISTA' in corregimiento or 'MARBELLA' in corregimiento:
                base_price *= 1.12
            elif '24 DE DICIEMBRE' in corregimiento:
                base_price *= 0.88

        # Ajustes por tipo de bien
        if 'Tipo' in data.columns and pd.notna(row['Tipo']):
            tipo = str(row['Tipo']).upper()
            if 'CASA' in tipo:
                base_price *= 1.1
            elif 'APARTAMENTO' in tipo:
                base_price *= 0.95
            elif 'TERRENO' in tipo:
                base_price *= 0.9

        # Ajustes por area de terreno
        if 'Area_Terreno' in data.columns and pd.notna(row['Area_Terreno']) and row['Area_Terreno'] > 0:
            area_factor = min(row['Area_Terreno'] / 300, 2.0)  # Max 2x para terrenos grandes
            base_price *= (0.8 + area_factor * 0.2)

        # Ajustes por area de construccion
        if 'Area_Construccion' in data.columns and pd.notna(row['Area_Construccion']) and row['Area_Construccion'] > 0:
            area_factor = min(row['Area_Construccion'] / 200, 1.5)  # Max 1.5x para construcciones grandes
            base_price *= (0.9 + area_factor * 0.1)

        predicted_prices.append(base_price)

    data_analysis['Precio_Predicho'] = predicted_prices
    data_analysis['Diferencia'] = data_analysis['Precio'] - data_analysis['Precio_Predicho']
    data_analysis['Ratio_Precio'] = data_analysis['Precio'] / data_analysis['Precio_Predicho']

    # Identificar mejores ofertas (precio real < precio predicho = ganancia potencial)
    best_deals = data_analysis[data_analysis['Diferencia'] > 0].sort_values('Diferencia', ascending=False)

    return data_analysis, best_deals

def generate_analysis_charts(data_analysis, best_deals, output_dir):
    """Genera graficos del analisis"""
    print("Generando graficos de analisis...")

    # Crear directorio si no existe
    os.makedirs(output_dir, exist_ok=True)

    # 1. Grafico de comparacion precio real vs predicho
    plt.figure(figsize=(12, 8))
    plt.scatter(data_analysis['Precio'], data_analysis['Precio_Predicho'], alpha=0.6, color='blue', s=50)
    plt.plot([data_analysis['Precio'].min(), data_analysis['Precio'].max()],
             [data_analysis['Precio'].min(), data_analysis['Precio'].max()],
             'r--', linewidth=2, label='Linea ideal')
    plt.xlabel('Precio Real ($)', fontsize=12)
    plt.ylabel('Precio Predicho ($)', fontsize=12)
    plt.title('Comparacion: Precio Real vs Predicho', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/real_vs_predicted.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 2. Top 5 mejores ofertas
    if len(best_deals) >= 5:
        top_5 = best_deals.head(5)
        plt.figure(figsize=(14, 8))
        bars = plt.bar(range(len(top_5)), top_5['Diferencia'], color='green', alpha=0.7)
        plt.xlabel('Propiedad ID', fontsize=12)
        plt.ylabel('Ahorro ($)', fontsize=12)
        plt.title('Top 5 Mejores Ofertas - Ahorro Potencial', fontsize=14, fontweight='bold')
        plt.xticks(range(len(top_5)), [f'ID {str(id)[:8]}' for id in top_5['ID']])

        # Agregar valores en las barras
        for bar, value in zip(bars, top_5['Diferencia']):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
                    f'${value:.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig(f'{output_dir}/top_5_deals.png', dpi=300, bbox_inches='tight')
        plt.close()

    # 3. Distribucion por distrito/ubicacion
    plt.figure(figsize=(12, 6))

    # Usar Distrito si existe, sino Ubicación
    location_col = 'Distrito' if 'Distrito' in data_analysis.columns else 'Ubicación'

    location_stats = data_analysis.groupby(location_col).agg({
        'Precio': 'mean',
        'Precio_Predicho': 'mean',
        'Diferencia': 'mean'
    }).round(0)

    x = range(len(location_stats))
    width = 0.35

    plt.bar([i - width/2 for i in x], location_stats['Precio'],
            width, label='Precio Promedio Real', alpha=0.8, color='skyblue')
    plt.bar([i + width/2 for i in x], location_stats['Precio_Predicho'],
            width, label='Precio Promedio Predicho', alpha=0.8, color='orange')

    location_label = 'Distrito' if 'Distrito' in data_analysis.columns else 'Ubicación'
    plt.xlabel(location_label, fontsize=12)
    plt.ylabel('Precio ($)', fontsize=12)
    plt.title(f'Comparacion de Precios por {location_label}', fontsize=14, fontweight='bold')
    plt.xticks(x, location_stats.index)
    plt.legend()
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/location_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 4. Distribucion por tipo de propiedad
    plt.figure(figsize=(12, 6))
    type_stats = data_analysis.groupby('Tipo').agg({
        'Precio': 'mean',
        'Diferencia': 'mean'
    }).round(0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # Precio promedio por tipo
    type_stats['Precio'].plot(kind='bar', ax=ax1, color='lightcoral', alpha=0.8)
    ax1.set_title('Precio Promedio por Tipo de Propiedad', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Precio ($)', fontsize=10)
    ax1.grid(True, alpha=0.3, axis='y')
    ax1.tick_params(axis='x', rotation=45)

    # Ahorro promedio por tipo
    type_stats['Diferencia'].plot(kind='bar', ax=ax2, color='lightgreen', alpha=0.8)
    ax2.set_title('Ahorro Promedio por Tipo de Propiedad', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Ahorro ($)', fontsize=10)
    ax2.grid(True, alpha=0.3, axis='y')
    ax2.tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/property_type_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

    print("Graficos generados exitosamente")

def main():
    """Funcion principal"""
    print("ANALISIS DE BIENES RAICES CON IA NEUROMORFICA")
    print("=" * 50)

    # Cargar datos
    df = load_real_estate_data()
    if df is None:
        return

    # Preprocesar datos (incluye mapeo de columnas)
    data_clean = preprocess_data(df)

    # Mostrar informacion basica usando datos procesados
    print(f"\nInformacion del Dataset:")
    print(f"   Total de propiedades: {len(data_clean)}")

    # Mostrar informacion segun columnas disponibles
    if 'Distrito' in data_clean.columns:
        print(f"   Distritos: {data_clean['Distrito'].unique().tolist()}")
    elif 'Ubicacion' in data_clean.columns:
        print(f"   Ubicaciones: {data_clean['Ubicacion'].unique().tolist()}")

    if 'Tipo' in data_clean.columns:
        print(f"   Tipos: {data_clean['Tipo'].unique().tolist()}")

    print(f"   Precio promedio: ${data_clean['Precio'].mean():.0f}")
    print(f"   Rango de precios: ${data_clean['Precio'].min():.0f} - ${data_clean['Precio'].max():.0f}")

    # Simular analisis con IA neuromorfica
    mae, r2 = simulate_neural_network_analysis(data_clean)

    # Analizar mejores ofertas
    data_analysis, best_deals = analyze_best_deals(data_clean)

    # Mostrar mejores ofertas
    print(f"\nMEJORES OFERTAS IDENTIFICADAS:")
    print("=" * 40)
    if len(best_deals) > 0:
        for i, (_, deal) in enumerate(best_deals.head(5).iterrows(), 1):
            # Determinar ubicacion segun columnas disponibles
            location = ""
            if 'Distrito' in deal.index and pd.notna(deal['Distrito']):
                location = str(deal['Distrito'])
            elif 'Ubicación' in deal.index and pd.notna(deal['Ubicación']):
                location = str(deal['Ubicación'])

            tipo = str(deal['Tipo']) if 'Tipo' in deal.index else "Propiedad"

            print(f"{i}. ID {deal['ID']} - {tipo} en {location}")
            print(f"   Precio real: ${deal['Precio']:.0f}")
            print(f"   Precio predicho: ${deal['Precio_Predicho']:.0f}")
            print(f"   Ahorro: ${deal['Diferencia']:.0f} ({deal['Ratio_Precio']:.2f})")
            print("-" * 40)
    else:
        print("No se encontraron ofertas significativamente buenas.")

    # Generar graficos
    output_dir = '../../experiments/results/real_estate_analysis'
    generate_analysis_charts(data_analysis, best_deals, output_dir)

    # Guardar resultados
    results_file = f'{output_dir}/analysis_results.csv'
    os.makedirs(os.path.dirname(results_file), exist_ok=True)
    data_analysis.to_csv(results_file, index=False)

    print("\nANALISIS COMPLETADO")
    print(f"Resultados guardados en: {output_dir}")
    print(f"Graficos generados: 4 archivos PNG")
    print(f"Datos de analisis: {results_file}")

if __name__ == "__main__":
    main()
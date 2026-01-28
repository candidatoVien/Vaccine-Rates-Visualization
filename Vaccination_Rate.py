#==================================================================
#Design and Developed by: MARY ANN ABELA 
#                         VANIZA A. ABENIR
#                         CHRISTINE MAE C. BANCULO
#                         BABY JANE V. BARRUN
#                         VIEN ADAH O. CANDIDATO
# All Rights Reserved 2026 | Group 3
# Date of Completion: January 29, 2026"
# Assignment 01: Research-Based Data Visualization Using Python
#==================================================================

import pandas as panda
import matplotlib.pyplot as plot
import numpy as nump


data = {
    'Year': [2021, 2022, 2023],
    'First Dose': [60496961, 68808944, 75703581],
    'Fully Vaccinated': [46383951, 63219944, 78443972],
    'Booster Dose': [1267508, 21166489, 23811248]
}

df = panda.DataFrame(data)


cols = ['First Dose', 'Fully Vaccinated', 'Booster Dose']
df[cols] = df[cols].apply(lambda x: x / 1_000_000)


plot.figure(figsize=(14, 6))

# Bar Graph Visualization
plot.subplot(1, 2, 1)

x_indexes = nump.arange(len(df['Year'])) 
width = 0.25

plot.bar(x_indexes - width, df['First Dose'], width=width, label='First Dose', color='#1f77b4')
plot.bar(x_indexes, df['Fully Vaccinated'], width=width, label='Fully Vaccinated', color='#2ca02c')
plot.bar(x_indexes + width, df['Booster Dose'], width=width, label='Booster Dose', color='#ff7f0e')

plot.xticks(ticks=x_indexes, labels=df['Year'])

plot.title('Vaccination Status Comparison (2021-2023)')
plot.xlabel('Year')
plot.ylabel('Number of Individuals (in Millions)')
plot.legend()
plot.grid(axis='y', linestyle='--', alpha=0.7)

# Line Graph Visualization 
plot.subplot(1, 2, 2)
plot.plot(df['Year'], df['First Dose'], marker='o', label='First Dose', color='#1f77b4', linewidth=2)
plot.plot(df['Year'], df['Fully Vaccinated'], marker='s', label='Fully Vaccinated', color='#2ca02c', linewidth=2)
plot.plot(df['Year'], df['Booster Dose'], marker='^', label='Booster Dose', color='#ff7f0e', linewidth=2)

plot.title('Vaccination Trends Over Time')
plot.xlabel('Year')
plot.ylabel('Number of Individuals (in Millions)')
plot.xticks(df['Year'])
plot.legend()
plot.grid(True, linestyle=':', alpha=0.6)

plot.tight_layout()
plot.show()

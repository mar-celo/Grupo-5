#libs/graficos_lib.py

# Biblioteca para criação de gráficos
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


# Função para plotar gráfico de linhas
def plotar_grafico_linhas(ds, x, y, titulo, xlabel, ylabel):
    plt.figure(figsize=(16, 8))
    plt.plot(ds[x], ds[y], marker='o', color='steelblue')
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.tight_layout()  
    plt.show()


def plot_time_series(df, value, groupby='country', top_n=6, title=None):
    '''Plota séries temporais dos top_n países por média do indicador.'''
    mean_by_country = df.groupby(groupby)[value].mean().sort_values(ascending=False)
    chosen = mean_by_country.head(top_n).index
    plt.figure(figsize=(10,6))
    for c in chosen:
        sub = df[df[groupby] == c]
        plt.plot(sub['year'], sub[value], marker='o', label=c)
    plt.xlabel('Year')
    plt.ylabel(value)
    plt.title(title or f'Séries temporais de {value} — top {top_n} por média')
    plt.legend(ncol=2)
    plt.tight_layout()
    plt.show()

def boxplot_by_continent(df, value, title=None):
    plt.figure(figsize=(10,6))
    sns.boxplot(data=df, x='continent', y=value)
    plt.title(title or f'Boxplot de {value} por continente')
    plt.tight_layout()
    plt.show()

def scatter_with_regression(df, x, y, hue=None, log_x=False, title=None):
    plt.figure(figsize=(8,6))
    sns.regplot(data=df, x=x, y=y, scatter_kws={'s':15}, lowess=True)
    if hue is not None:
        # fallback: just show colored scatter
        sns.scatterplot(data=df, x=x, y=y, hue=hue, legend='brief', alpha=0.7)
    plt.xscale('log' if log_x else 'linear')
    plt.title(title or f'{y} vs {x}')
    plt.tight_layout()
    plt.show()

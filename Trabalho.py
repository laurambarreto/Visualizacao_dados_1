import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

data = pd.read_csv ("HappinessRanking.csv") # lê o ficheiro csv

df = pd.DataFrame (data = data) # cria um dataframe com os dados do ficheiro

print (df ['Happiness Score'])

bins = [0,2,4,6,8,10] # definir os intervalos de classificação

# Happiness Score:
# (0-2) - Very sad; (2-4) - Sad; (4-6) - Neutral; (6-8) - Happy; (8-10) - Very happy

labels = ['Very sad (0-2)', 'Sad (2-4)', 'Satisfactory (4-6)', 'Happy (6-8)', 'Very happy (8-10)'] # classes de Happiness Score

df['Happiness Classification'] = pd.cut (df['Happiness Score'], bins = bins, labels = labels, include_lowest = True) 

# pd.cut - permite dividir dados em categorias ou intervalos (bins)
# include_lowest permite que 0 seja incluído

print (df['Happiness Classification'])

counts = df ['Happiness Classification'].value_counts ().sort_index ().reset_index ()
# Conta as ocorrências de cada um dos intervalos de happiness score

counts.columns = ['Happiness Classification', 'Total Records']
# define duas novas colunas

colors = ["#ffe4ec","#ffc1d5","#fa8fb1","#fc6998","#f74780"]
# define as cores que serão usadas para as barras

visualization1 = px.bar (counts, x = 'Happiness Classification', y = 'Total Records',
                         title = 'Total Records per level of happiness score', 
                         text = 'Total Records',
                         color = 'Happiness Classification',
                         color_discrete_sequence = colors) # para mostrar cada barra com as 
                                                           # definidas anteriormente

visualization1.update_layout (
    xaxis_title = 'Happiness Classes (Happiness Score)', # nome do eixo x
    yaxis_title = 'Total Records', # nome do eixo y
    coloraxis_showscale = False, # mostra barra lateral com gradiente de cores
    title_x = 0.5 # centra o título
)

visualization1.update_xaxes (tickfont = dict (size = 13)) # ajusta o tamanho da letra
# das classes do eixo x

visualization1.show ()
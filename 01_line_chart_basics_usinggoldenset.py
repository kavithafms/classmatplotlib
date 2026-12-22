import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.font_manager
import warnings
warnings.filterwarnings('ignore')

def basics_graph():
    # sem = [1,2,3,4,5]
    # perc = [66,77,56,43,87]
    df = pd.read_excel(r'Linegraph.xlsx')
    print(df)
    sem = df['Semister']
    perc = df['Percentage']
    plt.figure(figsize=(10,10))
    plt.plot(sem,perc,label="Performance Sheet", color="red",linewidth=1)
    plt.xlabel("Semester")
    plt.ylabel("Percentage")
    plt.xticks(range(1,30,2))
    plt.yticks(range(0,200,10))
    plt.legend()
    plt.savefig('mygraph.png')
    plt.show()


basics_graph()


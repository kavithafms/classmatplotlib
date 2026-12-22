import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.font_manager
import warnings
warnings.filterwarnings('ignore')

def basics_graph():
    sem = [1,2,3,4,5]
    perc = [66,77,56,43,87]

    plt.figure(figsize=(10,10))
    plt.plot(sem,perc,label="performance sheet", color="red",linewidth=1)
    plt.xlabel("semester")
    plt.ylabel("percentage")
    plt.xticks(range(1,8,2))
    plt.yticks(range(0,100,10))
    plt.legend()
    #plt.savefig('mygraph.png')
    plt.show()


basics_graph()


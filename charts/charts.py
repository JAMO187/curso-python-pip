import matplotlib.pyplot as plt

def generate_pie_chart():
    labels = ['A', 'B', 'C']
    values = [200, 3000, 120]

    fig, ax = plt.subplots()
    ax.pie(values, labels=labels)
    plt.savefig('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/charts/pie.png')
    plt.close()
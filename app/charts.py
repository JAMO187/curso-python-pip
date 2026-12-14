import matplotlib.pyplot as plt
'''
def generate_bar_chart():
    labels = ['a', 'b', 'c']
    values = [100, 200, 300]
    
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    plt.show()

if __name__ == '__main__':
    generate_bar_chart()
'''


def generate_bar_chart(name, labels, values):
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    plt.savefig(f'C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/img/{name}_bar.png')
    plt.close()
    #plt.show()

def generate_pie_chart(labels, values):
    fig, ax = plt.subplots()
    ax.pie(values, labels = labels )
    ax.axis('equal')
    plt.savefig('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/img/pie.png')
    plt.close()
    #plt.show()

if __name__ == '__main__':
    labels = ['a', 'b', 'c']
    values = [10, 20, 6]
    # generate_bar_chart(labels, values)
    generate_pie_chart(labels, values)
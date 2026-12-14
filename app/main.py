import utils
import read_csv
import charts
import pandas as pd


# Ejemplo 3 con PANDAS
def run3():

    df = pd.read_csv('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/data.csv')
    df = df[df['Continent'] == 'South America']
    countries  = df['Country/Territory'].values 
    percentages = df['World Population Percentage'].values
    '''
    # capturar el contenido de archivo .csv
    data2 = read_csv.read_csv('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/data.csv')
    # Filtar el contenido del .csv por continente
    data2 = list(filter(lambda item: item['Continent'] == 'South America', data2))
    # extraer la columna de los paises
    countries = list(map(lambda x: x['Country/Territory'], data2))
    # extraer los datos de la columna de porcentage de poblacion
    percentages = list(map(lambda x: x['World Population Percentage'], data2))
    '''
    # generar la grafica con los valores filtrados y extraidos
    charts.generate_pie_chart(countries, percentages)


# Ejemplo 2
def run2():
    # capturar el contenido de archivo .csv
    data2 = read_csv.read_csv('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/data.csv')
    # Filtar el contenido del .csv por continente
    data2 = list(filter(lambda item: item['Continent'] == 'South America', data2))
    # extraer la columna de los paises
    countries = list(map(lambda x: x['Country/Territory'], data2))
    # extraer los datos de la columna de porcentage de poblacion
    percentages = list(map(lambda x: x['World Population Percentage'], data2))
    # generar la grafica con los valores filtrados y extraidos
    charts.generate_pie_chart(countries, percentages)
                     


# Ejemplo 1
def run1():
    # capturar el contenido de archivo .csv
    data1 = read_csv.read_csv('C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/data.csv')
    # Por consola escribir el pais a validar
    country1 = input('Type Country -> ')
    pais = country1
    # ejecutar el metodo del archivo utils.py
    result1 = utils.population_by_country_csv(data1, country1)

    if len(result1) > 0:
        country1 = result1[0]
        labels, values = utils.get_population_1(country1)
        #print(labels, values)
        print('Esta fue lo que escribiste -->> ', pais)
        #charts.generate_bar_chart(pais, labels, values)
        charts.generate_bar_chart(country1['Country/Territory'], labels, values)

data = [
        {
            'Country': 'Colombia',
            'Population': 500
        },
        {
            'Country': 'Bolivia',
            'Population': 250
        }
    ]

def run():
    keys, values = utils.get_population()
    print(keys, values)

    print(utils.A)

    country = input('Type Country -> ')
    result = utils.population_by_country(data, country)

    #result = utils.population_by_country(data, 'Colombia')
    print(result)



if __name__ == '__main__':
    run3()
    #run2()
    #run1()
    #run()
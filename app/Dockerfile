FROM python:3.10

WORKDIR C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app
COPY requirements.txt C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/requirements.txt

RUN pip install --no-cache-dir --upgrade -r C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app/requirements.txt

COPY . C:/Users/jaime.marin/Documents/Inetum/Platzi/Curso_Python_2/py-project/app

CMD bash -c "while true; do sleep1; done"
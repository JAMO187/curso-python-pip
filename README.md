# Steps Game
``` sh
git clone
cd game
python3 main.py
```

# -> Para correr el juego debes segir las siguientes instrucciones en la terminal:
``` sh
git clone
cd app
python -m venv env
env\Scripts\activate.bat
pip install -r requirements.txt
python3 main.py
```

# -> Como cargar los ajustes al projecto a git
```
git status
git add *
git add ../README.md
git commit -m "add files"
git push origin main
```
# -> Generar entorno virtual de python
Esto nos permite tener diferentes versiones de librerias (Modulos - Paquetes) segun la necesidad
Crear el entorno virtual para cada proyecto independinete por linea de comandos en la ruta de cada proyecto
```
python -m venv env
```
despues de ejecutado el comando anterior se debio crear un directorio con el nombre "env" dentro del proyecto
activar el entorno virtual
```
env\Scripts\activate.bat
```
Descativar el entorno virtual
```
env\Scripts\deactivate.bat
```
# -> creacion de requirements
Nos permite tener el listado completo de ls librerias necesarias para el projeecto
Listar las librerias requeridas para el funcionamiento del projecto
```
pip freeze
```
Enviar el listado de libreriar al archivo "requirements.txt"
```
pip freeze > requirements.txt
```
Instalar las librerias requeridas para el projecto 
```
pip install -r requirements.txt
```

# -> creacion de servidor web "web-server"
instalar libreria fastapi y uvicorn para servicio web
```
pip install fastapi
pip install "uvicorn[standard]"
```
Creacion del entorno web
```
uvicorn main:app --reload
```
al finalizar de la ejecucion mostrara un servicio web que podra ser visible cargando la siguiente URL
http://127.0.0.1:8000
http://localhost:8000/

# -> Docker
Se instalao WSL y Docker

Crear los archivos docker-compose.yml y Dockerfile
para instalar y crear nuestro Docker

```
docker-compose build
```
[+] up 3/3
 ✔ Image app-app-csv       Built                                                                                                                  143.4s
 ✔ Network app_default     Created                                                                                                                  0.0s
 ✔ Container app-app-csv-1 Started                                                                                                                  0.7s
Despues de creado el Docker se procede con iniciarlo
```
docker-compose up -d
```
[+] up 1/1
 ✔ Container app-app-csv-1 Running                                                                                                                  0.0s
para ver el estado del Docker
```
docker-compose ps
```
NAME            IMAGE         COMMAND                  SERVICE   CREATED         STATUS         PORTS
app-app-csv-1   app-app-csv   "/bin/sh -c 'bash -c…"   app-csv   2 minutes ago   Up 2 minutes

Como acceder a nuestro contenedopr despues de creado
```
docker-compose exec app-csv bash
```
Para salir del conenedor ejecutar 
```
exit
docker-compose down
```
Para enlasar el sistema de archivos local con el entorno Docker

# -> Configuracion de cuenta
```
git config --global user.name "JAMO187"
git config --global user.email jaime.marin@inetum.com
```
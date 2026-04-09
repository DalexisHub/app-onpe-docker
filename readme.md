# 🐳 Consulta de Miembros de Mesa - ONPE (Simulado)

Aplicación web desarrollada con Flask que permite consultar si una persona es miembro de mesa mediante su DNI (simulación tipo ONPE) y almacenar los resultados en un archivo Excel descargable.

---

## 📌 Funcionalidades

* Ingreso de DNI
* Consulta automática (simulada)
* Registro en archivo Excel
* Descarga del Excel generado
* Contenerización con Docker

---

## 🛠️ Tecnologías utilizadas

* Python 3.11
* Flask
* OpenPyXL
* Docker

---

## 📂 Estructura del proyecto

```
.
├── app.py
├── requirements.txt
├── Dockerfile
├── Dockerfile.optimizado
├── Dockerfile.multistage
└── README.md
```

---

## 🚀 Pasos de instalación y ejecución

### 🔹 Opción 1: Ejecutar con Python (local)

1. Clonar el repositorio:

```
git clone https://github.com/TU-USUARIO/TU-REPO.git
cd TU-REPO
```

2. Instalar dependencias:

```
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```
python app.py
```

4. Abrir en navegador:

```
http://localhost:5000
```

---

### 🔹 Opción 2: Ejecutar con Docker (recomendado)

1. Construir la imagen:

```
docker build -f Dockerfile.multistage -t app-onpe:v1 .
```

2. Ejecutar el contenedor:

```
docker run -d -p 5002:5000 --name contenedor-onpe app-onpe:v1
```

3. Acceder desde el navegador:

```
http://localhost:5002
```

---

### 🔄 Reiniciar la aplicación (cuando cambias código)

```
docker stop contenedor-onpe
docker rm contenedor-onpe
docker build -f Dockerfile.multistage -t app-onpe:v1 .
docker run -d -p 5002:5000 --name contenedor-onpe app-onpe:v1
```

---

## 📊 Datos de prueba

Puedes usar los siguientes DNIs:

* 70631403
* 60759836

---

## 📥 Descarga

Desde la aplicación puedes descargar el archivo Excel generado con los registros realizados.

---

## 🧠 Descripción técnica

La aplicación utiliza una función simulada tipo API que retorna información asociada a un DNI. Esta información es procesada y almacenada en un archivo Excel utilizando la librería OpenPyXL.

---

## 📌 Autor

* Diego Alexis

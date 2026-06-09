# Hospital Management API

A REST API built using FastAPI, SQLAlchemy, PostgreSQL, and JWT Authentication for managing patients, doctors, and appointments.

## Features

* JWT Authentication
* Patient CRUD Operations
* Doctor CRUD Operations
* Appointment CRUD Operations
* Partial Updates using PATCH
* Request Validation with Pydantic
* PostgreSQL Database Integration
* Interactive API Documentation with Swagger UI

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic
* JWT Authentication
* Uvicorn

## Project Structure


app/
├── core/
├── models/
├── routes/
├── schemas/
├── database.py
└── main.py


## API Endpoints

### Authentication

* POST /register
* POST /login

### Patients

* GET /patients
* GET /patients/{id}
* POST /patients
* PATCH /patients/{id}
* DELETE /patients/{id}

### Doctors

* GET /doctors
* POST /doctors
* PATCH /doctors/{id}
* DELETE /doctors/{id}

### Appointments

* GET /appointments
* POST /appointments
* PATCH /appointments/{id}
* DELETE /appointments/{id}

## Screenshots

### Swagger UI

<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/31023528-cb4f-4864-84a8-c6a387552e4b" />


### Patient Endpoints

<img width="1906" height="768" alt="image" src="https://github.com/user-attachments/assets/3c92548a-2130-424e-bb22-ac06391397f9" />


### Doctor Endpoints

<img width="1858" height="499" alt="image" src="https://github.com/user-attachments/assets/1d22e7e6-d91f-4456-b9fe-ac9ec25e5f81" />


### Appointment Endpoints

<img width="1863" height="435" alt="image" src="https://github.com/user-attachments/assets/b2923e6b-d0b5-4f0c-8680-f7c0e18c336a" />


## Installation


git clone https://github.com/akash6391/Hospital-Management-API.git

cd Hospital-Management-API

pip install -r requirements.txt

uvicorn app.main:app --reload


## API Documentation

After running the server:


http://127.0.0.1:8000/docs


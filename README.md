# Face Authentication Service

A production-ready Face Authentication REST API built with **FastAPI**, **InsightFace**, **PostgreSQL**, and **Clean Architecture**.

This project performs secure biometric authentication by extracting facial embeddings, detecting spoof attacks, and verifying a user's identity using cosine similarity.

---

## Features

- Face Registration
- Face Authentication
- Automatic Face Detection
- Face Alignment
- 512-Dimensional Face Embedding Extraction
- Cosine Similarity Verification
- Secure Embedding Storage
- Anti-Spoof (Liveness Detection)

### Frontend Experience

- React Web Application
- Apple Face ID Inspired UI
- Automatic Camera Activation
- Hands-Free Face Capture
- Automatic Registration
- Automatic Authentication
- Live Camera Preview
- Registration/Login Mode Switching
- Retry Countdown After Multiple Failed Attempts
- Visual Authentication Feedback

### Backend

- FastAPI REST API
- Clean Architecture
- Service Layer
- Repository Pattern
- Dependency Injection
- PostgreSQL
- Swagger Documentation
- Structured Exception Handling
- Modular Face Processing Pipeline

---

# Technology Stack

## Backend

- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL
- Psycopg
- OpenCV
- NumPy
- InsightFace
- ONNX Runtime

## Frontend

- React
- Vite
- react-webcam
- JavaScript
- HTML5
- CSS3

## AI Models

- Buffalo_L (InsightFace)
- RetinaFace
- MiniFASNetV1SE
- MiniFASNetV2
- Silent Face Anti-Spoofing


# Architecture

Face Authentication Service

│
├── app/
│
│   ├── api/
│   │     └── routes/
│   │
│   ├── database/
│   │
│   ├── domain/
│   │
│   ├── engines/
│   │
│   ├── exceptions/
│   │
│   ├── repositories/
│   │
│   ├── services/
│   │      ├── authentication/
│   │      ├── registration/
│   │      ├── verification/
│   │      └── face_pipeline.py
│   │
│   ├── models/
│   │      └── anti_spoof/
│   │
│   └── main.py
│
├── frontend/
│      ├── src/
│      ├── public/
│      ├── package.json
│      └── vite.config.js
│
├── requirements.txt
├── .env.example
├── README.md
└── create_tables.py


-----------------------------



# Frontend Workflow

User Opens Web Application

        │

        ▼

Choose

Register

or

Authenticate

        │

        ▼

Enter User ID

        │

        ▼

Camera Opens Automatically

        │

        ▼

Face Detection

        │

        ▼

User Holds Still

        │

        ▼

Automatic Capture

        │

        ▼

POST Request

        │

        ▼

FastAPI Backend

        │

        ▼

Authentication Result

        │

        ▼

Success / Failure

---

# Security

The service includes multiple security layers:

- Automatic Face Detection
- Face Alignment
- Liveness Detection
- Spoof Attack Prevention
- Cosine Similarity Verification
- Secure Embedding Storage
- No Raw Face Images Stored
- Separation of Business Logic
- Exception-Based Error Handling


# Installation

Clone the repository

```bash
git clone https://github.com/Toja007/face_liveness-_authenticatiom_service.git

cd face_liveness-_authenticatiom_service
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create

```
.env
```

```
DATABASE_URL=postgresql+psycopg://username:password@localhost/face_auth
```

Create database tables

```bash
python create_tables.py
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

Run Frontend

```bash
cd frontend

npm install

npm run dev
```

GET /health

POST /register

POST /authenticate




# Demo

## Registration

1. Enter User ID

2. Camera activates automatically

3. Hold your face steady

4. Liveness Detection

5. Embedding Extraction

6. Embedding Stored

---

## Authentication

1. Enter User ID

2. Camera activates

3. Automatic Capture

4. Liveness Detection

5. Embedding Extraction

6. Compare with Stored Embedding

7. Authentication Result



## Future Improvements

- Docker Deployment
- Kubernetes Deployment
- JWT Authentication
- Refresh Tokens
- OAuth Integration
- Redis Cache
- Embedding Encryption
- GPU Inference
- Face Tracking
- Blink Detection
- Head Pose Challenge
- Audit Logging
- CI/CD Pipeline
- Prometheus Monitoring
- Grafana Dashboard
- Unit Testing
- Integration Testing
- Multi-User Sessions


# Face Authentication Service

> A production-ready biometric authentication system featuring automatic Face ID-style authentication, liveness detection, facial recognition, and secure embedding storage.

Built with **FastAPI**, **React**, **InsightFace**, **Silent Face Anti-Spoofing**, and **PostgreSQL**, this project demonstrates how modern computer vision and clean software architecture can be combined to deliver a secure, scalable, and user-friendly authentication solution.

Unlike traditional authentication systems that rely solely on passwords, this application verifies both the user's identity and liveness before granting access, significantly reducing the risk of impersonation and spoofing attacks.


## Silent Face Anti-Spoofing

This project incorporates the Silent Face Anti-Spoofing framework for liveness detection.

Original implementation:

Minivision AI Lab

Lead Author:
Zhuying (Minivision)

GitHub:
https://github.com/minivision-ai/Silent-Face-Anti-Spoofing

Paper:

Silent Face Anti-Spoofing

The project uses the MiniFASNetV1SE and MiniFASNetV2 models to distinguish live facial presentations from spoof attacks such as printed photographs or replayed images.

All rights and ownership of the anti-spoofing models and original implementation remain with the respective authors.


## InsightFace

Face detection, facial alignment and embedding extraction are powered by InsightFace.

Project:
InsightFace: 2D and 3D Face Analysis Project

Maintained by:
DeepInsight

GitHub:
https://github.com/deepinsight/insightface

Models Used

- Buffalo_L
- RetinaFace
- ArcFace Recognition

The InsightFace project and pretrained models remain the intellectual property of their respective authors.


## ONNX Runtime

Inference for both the face recognition and anti-spoofing models is accelerated using Microsoft's ONNX Runtime.

https://github.com/microsoft/onnxruntime


## Project Credits

This project integrates several state-of-the-art open-source computer vision models. While the underlying deep learning models are provided by their respective authors, the overall software architecture, REST API, face processing pipeline, frontend experience, database integration, orchestration layer, authentication workflow, and system integration were designed and implemented for this project.

### Developed By

Tochukwu Umunnakwe Precious

Machine Learning Engineer | Computer Vision Engineer

GitHub:
https://github.com/Toja007


![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![React](https://img.shields.io/badge/React-19-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-red)
![InsightFace](https://img.shields.io/badge/InsightFace-Buffalo_L-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

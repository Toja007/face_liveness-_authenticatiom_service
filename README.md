# Face Authentication Service

A production-ready Face Authentication REST API built with **FastAPI**, **InsightFace**, **PostgreSQL**, and **Clean Architecture**.

This project performs secure biometric authentication by extracting facial embeddings, detecting spoof attacks, and verifying a user's identity using cosine similarity.

---

## Features

- Face Registration
- Face Authentication
- Face Detection
- Face Alignment
- Face Embedding Extraction
- Anti-Spoof Detection
- Cosine Similarity Verification
- PostgreSQL Embedding Storage
- Clean Architecture
- Repository Pattern
- Dependency Injection
- RESTful API
- Swagger Documentation
- Docker Ready (Future)
- pgvector Support (Planned)

---

# Architecture

The application follows **Clean Architecture (Domain-Driven Design)** to ensure scalability, maintainability, and testability.

```
Client
    │
    ▼
FastAPI API
    │
    ▼
Orchestrators
    │
    ▼
Face Processing Pipeline
    │
    ▼
Application Services
    │
    ▼
Repositories
    │
    ▼
PostgreSQL
```

Business logic is completely isolated from the framework and database implementation.

---

# Project Structure

```
app/

├── api/
│   └── routes/
│
├── database/
│   ├── models.py
│   ├── session.py
│   └── base.py
│
├── domain/
│
├── engines/
│
├── exceptions/
│
├── repositories/
│
├── services/
│   ├── authentication/
│   ├── registration/
│   ├── verification/
│   └── face_pipeline.py
│
├── utils/
│
└── main.py
```

---

# Registration Flow

```
POST /register

        │
        ▼

Receive Image

        │
        ▼

Face Detection

        │
        ▼

Face Alignment

        │
        ▼

Anti-Spoof Detection

        │
        ▼

Embedding Extraction
(InsightFace)

        │
        ▼

Registration Service

        │
        ▼

Check User Exists

        │
        ▼

Store Embedding

        │
        ▼

PostgreSQL
```

---

# Authentication Flow

```
POST /authenticate

        │
        ▼

Receive Image

        │
        ▼

Face Detection

        │
        ▼

Face Alignment

        │
        ▼

Anti-Spoof Detection

        │
        ▼

Embedding Extraction

        │
        ▼

Load Stored Embedding

        │
        ▼

Cosine Similarity

        │
        ▼

Authentication Result
```

---

# Face Pipeline

Every incoming image passes through the same processing pipeline.

```
Image

↓

Decode Image

↓

Face Detection

↓

Face Alignment

↓

Anti-Spoof Detection

↓

Embedding Extraction

↓

FaceContext
```

The generated **FaceContext** object contains

- Original Image
- Detected Face
- Bounding Box
- Face Embedding
- Verification Result

---

# API Endpoints

## Health Check

```
GET /health
```

Response

```json
{
    "status": "ok"
}
```

---

## Register User

```
POST /register
```

Request

```
multipart/form-data

user_id
selfie
```

Example Response

```json
{
    "message":"User registered successfully."
}
```

---

## Authenticate User

```
POST /authenticate
```

Request

```
multipart/form-data

user_id
selfie
```

Example Response

```json
{
    "authenticated": true,
    "similarity": 0.87
}
```

---

# Database

Current implementation uses PostgreSQL.

Table

```
user_embeddings
```

Columns

| Column | Type |
|---------|------|
| user_id | VARCHAR |
| embedding | Vector (512 floats) |
| created_at | Timestamp |

Currently the embeddings are stored as float arrays using SQLAlchemy.

Future versions will migrate to **pgvector** for native vector search and indexing.

---

# Verification

The verification engine performs

```
Probe Embedding

        +

Stored Embedding

        │

Cosine Similarity

        │

Threshold Comparison

        │

Matched / Not Matched
```

The similarity score is returned together with the authentication decision.

---

# Error Handling

Possible API errors

- User already exists
- User not registered
- Face not detected
- Multiple faces detected
- Spoof attack detected
- Face verification failed
- Invalid image

---

# Technologies

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- NumPy
- OpenCV
- InsightFace
- ONNX Runtime
- Swagger UI

---

# Design Principles

The project follows

- Clean Architecture
- Repository Pattern
- Dependency Injection
- Domain Models
- Service Layer
- Orchestrators
- Separation of Concerns
- Single Responsibility Principle

---

# Mobile Application Workflow

Although Swagger accepts uploaded images for testing, the intended production workflow is entirely camera-based.

### Registration

```
Open App

↓

Tap Register

↓

Camera Opens

↓

Live Face Capture

↓

POST /register

↓

Embedding Stored
```

### Authentication

```
Open App

↓

Tap Login

↓

Camera Opens

↓

Live Face Capture

↓

POST /authenticate

↓

Authentication Result

↓

Access Granted
```

The end user never manually uploads images. The mobile application captures a frame from the device camera and sends it securely to the API.

---

# Future Improvements

- pgvector support
- JWT Authentication
- Refresh Tokens
- Liveness Challenge (Blink Detection)
- Multi-Face Enrollment
- Embedding Encryption
- Docker Deployment
- Kubernetes Deployment
- Redis Caching
- Rate Limiting
- Audit Logs
- Face Embedding Versioning
- Monitoring with Prometheus
- CI/CD Pipeline
- Unit Tests
- Integration Tests

---

# Acknowledgements

This project builds upon several outstanding open-source projects.

## InsightFace

Face detection, alignment, and embedding extraction are powered by **InsightFace**.

Paper:

```
InsightFace: 2D and 3D Face Analysis Project
```

GitHub

https://github.com/deepinsight/insightface

Authors

DeepInsight Team

---

## Buffalo_L Model

Facial embeddings are extracted using the **Buffalo_L** model distributed with InsightFace.

The model provides:

- Face Detection
- Face Alignment
- Gender & Age Estimation
- 512-dimensional Face Embeddings

---

## Silent Face Anti-Spoofing

Anti-spoof detection is based on the Silent Face Anti-Spoofing project.

Paper

```
Silent Face Anti-Spoofing
```

GitHub

https://github.com/minivision-ai/Silent-Face-Anti-Spoofing

Authors

MiniVision AI Lab

---

## ONNX Runtime

Inference is accelerated using Microsoft's ONNX Runtime.

https://github.com/microsoft/onnxruntime

---

# License

This project is released under the MIT License.

Please note that the embedded third-party models retain their original licenses.

Refer to the respective repositories for licensing details.

---

# Author

**Tochukwu Umunnakwe Precious**

Mechanical Engineer • Machine Learning Engineer • Computer Vision Enthusiast

GitHub:
https://github.com/Toja007

---

*"Secure, scalable, and production-ready face authentication built with modern AI and clean software architecture."*
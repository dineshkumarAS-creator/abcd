# 🔄 TradeFlow AI - Architecture & Data Flow

This document details the architectural design and core data flows of the TradeFlow AI platform.

## 🏗️ High-Level Architecture

```mermaid
graph TD
    User((User))
    Frontend[Frontend (React/Vite)]
    Backend[Backend API (FastAPI)]
    DB[(PostgreSQL DB)]
    Storage[Supabase Storage]
    AI[Google Gemini AI]
    
    User -->|Interacts| Frontend
    Frontend -->|HTTPS/REST| Backend
    Backend -->|read/write| DB
    Backend -->|store/retrieve| Storage
    Backend -->|extract/analyze| AI
    
    subgraph "External Services"
        AI
    end
    
    subgraph "Infrastructure"
        DB
        Storage
    end
```

## 🧩 Core Modules & Relationships

```mermaid
erDiagram
    User ||--o{ Shipment : creates
    User ||--o{ Quote : manages
    Shipment ||--o{ Document : contains
    Shipment ||--o{ Quote : has
    Shipment ||--o{ TrackingEvent : has
    
    User {
        string id
        string email
        string role "supplier|forwarder|buyer"
    }
    
    Shipment {
        string id
        string status
        string origin
        string destination
    }
    
    Document {
        string id
        string type
        string url
        float confidence_score
    }
```

## 🔄 Detailed Workflows

### 1. Shipment Creation & AI Extraction Flow

This flow describes how a Supplier creates a shipment by uploading an invoice, which is then processed by AI.

```mermaid
sequenceDiagram
    participant Supplier
    participant Frontend
    participant Backend
    participant Storage
    participant AI
    
    Supplier->>Frontend: Upload Invoice (PDF)
    Frontend->>Backend: POST /api/documents/upload
    Backend->>Storage: Store File
    Storage-->>Backend: File URL
    
    par Async Extraction
        Backend->>AI: Send Document for Analysis
        AI-->>Backend: Extracted JSON Data (98% conf.)
    end
    
    Backend-->>Frontend: Return Extracted Data
    Frontend->>Supplier: Show Form (Pre-filled)
    Supplier->>Frontend: Verify & Edit Data
    Frontend->>Backend: POST /api/shipments (Create)
    Backend-->>Supplier: Shipment Created (Draft)
```

### 2. Quote Request & Acceptance Flow

The interaction between Suppliers (requesting quotes) and Forwarders (submitting quotes).

```mermaid
sequenceDiagram
    participant Supplier
    participant Backend
    participant Forwarder
    
    Supplier->>Backend: Status update -> "pending_quote"
    Backend->>Forwarder: Notify (Email/In-app)
    Forwarder->>Backend: GET /api/forwarder/quote-requests
    Forwarder->>Backend: POST /api/quotes (Submit Quote)
    
    Backend->>Supplier: Notify (New Quote)
    Supplier->>Backend: GET /api/shipments/:id/quotes
    Supplier->>Backend: POST /api/quotes/:id/accept
    
    Backend->>Backend: Update Quote -> "accepted"
    Backend->>Backend: Update Shipment -> "booked"
    Backend->>Forwarder: Notify (Quote Accepted)
```

### 3. Real-Time Tracking Flow

How tracking events are updated and pushed to stakeholders.

```mermaid
sequenceDiagram
    participant Forwarder
    participant Backend
    participant DB
    participant Stakeholders
    
    Forwarder->>Backend: POST /api/tracking (New Event)
    Note right of Forwarder: e.g. "Vessel Departed"
    Backend->>DB: Save Event
    
    par Notifications
        Backend->>Stakeholders: Notify Supplier
        Backend->>Stakeholders: Notify Buyer
    end
    
    Stakeholders->>Backend: GET /api/tracking
    Backend-->>Stakeholders: Return Full Timeline
```

## 🛠️ System Components

### Frontend (Client)
- **Tech**: React, Vite, TailwindCSS
- **Responsibility**: User Interface, Form Validation, State Management

### Backend (Server)
- **Tech**: Python, FastAPI, Pydantic
- **Responsibility**: Business Logic, API Endpoints, Auth, Orchestration

### Database
- **Tech**: PostgreSQL (via Supabase)
- **Responsibility**: Persistent storage of relational data (Users, Shipments, Quotes)

### AI Engine
- **Tech**: Google Gemini 1.5 Pro & Flash
- **Responsibility**: OCR, Data Extraction, Contextual Understanding

### Storage
- **Tech**: Supabase Storage
- **Responsibility**: Secure hosting of raw document files (PDFs, Images)

# 📘 TradeFlow AI - Master Project Documentation

**Version:** 1.0.0
**Status:** In Development
**Last Updated:** December 2024

---

## 🚀 Executive Summary

**TradeFlow AI** is a next-generation smart logistics platform designed to automate and streamline international shipping workflows. By connecting Suppliers, Freight Forwarders, and Buyers, the platform eliminates manual processes, reduces errors, and provides real-time visibility into the supply chain.

### Key Value Props
- **98% Data Entry Automation**: Using Google Gemini AI to extract data from invoices and packing lists.
- **End-to-End Visibility**: Real-time tracking from booking to delivery.
- **Efficient Quoting**: Streamlined RFQ (Request for Quote) process between suppliers and forwarders.

---

## 🛠️ Technology Stack

| Component | Technology | Description |
|-----------|------------|-------------|
| **Backend** | Python / FastAPI | High-performance async API framework |
| **Frontend** | React / Vite | Modern, fast web application |
| **Database** | PostgreSQL | Relational data integrity (via Supabase) |
| **Auth** | JWT / Supabase Auth | Secure role-based access control |
| **AI / ML** | Google Gemini 1.5 | Advanced document understanding & OCR |
| **Storage** | Supabase Storage | Secure cloud file storage |
| **Infrastructure** | Docker | Containerization for easy deployment |

---

## 👥 User Roles

1. **Supplier (Exporter)**
   - Creates shipments
   - Uploads documents
   - Requests and approves quotes
   - Tracks cargo

2. **Forwarder (Logistics Provider)**
   - Responds to quote requests
   - Manage logistics execution
   - Updates tracking milestones
   - Uploads transport documents

3. **Buyer (Importer)**
   - View only access
   - Monitors shipment arrivals
   - Downloads documents

---

## 🗄️ Database Architecture

### Core Tables

- `users`: Authentication and profile data.
- `shipments`: Central entity linking route, cargo, and status.
- `documents`: Metadata for uploaded files + AI extraction results.
- `quotes`: Pricing proposals linked to shipments and forwarders.
- `tracking_events`: Timeline of shipment progress (e.g., "Departed", "Arrived").
- `extraction_jobs`: Audit trail of AI processing tasks.

---

## 🔄 API Overview

The project follows a RESTful architecture.

### Base URL
`http://localhost:8000/api/v1`

### Key Endpoints

| Resource | Method | Endpoint | Description |
|----------|--------|----------|-------------|
| **Auth** | POST | `/auth/login` | Get access token |
| | POST | `/auth/register` | Create new account |
| **Shipments** | GET | `/shipments` | List all shipments |
| | POST | `/shipments` | Create new shipment |
| **Documents** | POST | `/documents/upload` | Upload & Auto-extract |
| **Quotes** | POST | `/quotes` | Submit a rate quote |
| **Tracking** | GET | `/tracking` | Get shipment timeline |

---

## 📂 Project Structure

```
trade-flow-ai/
├── auth/                 # Authentication logic & dependencies
├── carriers/             # Carrier specific integrations
├── customs/              # Customs & compliance logic
├── documents/            # Document upload & AI extraction
├── forwarder/            # Forwarder dashboards & specialized logic
├── middleware/           # Auth barriers & logging
├── quotes/               # Quoting engine
├── shipments/            # Core shipment CRUD & logic
├── tracking/             # Tracking event management
├── utils/                # Helpers (Email, Storage, Security)
├── main.py               # Application entry point
├── config.py             # Environment configuration
├── database.py           # DB connection setup
├── Dockerfile            # Container definition
└── docker-compose.yml    # Orchestration config
```

---

## 📖 How to Run

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (optional)

### Backend Setup
1. Navigate to directory:
   ```bash
   cd trade-flow-ai
   ```
2. Create virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup
1. Navigate to frontend directory (if separate, otherwise see root):
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start dev server:
   ```bash
   npm run dev
   ```

---

## ✅ Feature Checklist

- [x] User Authentication (JWT)
- [x] Document Upload to Cloud
- [x] AI Data Extraction (Gemini)
- [x] Shipment CRUD
- [x] Quoting System
- [x] Tracking Timeline
- [ ] Export to PDF
- [ ] Email Notifications
- [ ] Payment Gateway Integration

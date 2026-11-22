# 🔍 Visual Inspection System

### AI-Powered Industrial Quality Inspection Platform

An intelligent visual inspection system designed to identify defective and normal products using computer vision and AI. The platform helps streamline quality control by allowing engineers to upload product images, review inspection results, and enabling supervisors to monitor and manage inspection activities.

## 🚀 Project Overview

Visual Inspection is a web-based application developed for **MRIT Hackathon – Round 2**.

The system uses a machine learning classification model to analyze product images and predict whether a product is defective or normal. It provides role-based dashboards for administrators, engineers, and supervisors.

## ✨ Key Features

- **AI-Based Defect Detection:** Analyzes product images and predicts defective or normal conditions.
- **Engineer Dashboard:** Upload product images and view inspection results.
- **Supervisor Dashboard:** Review inspection records and manage inspection decisions.
- **Admin Dashboard:** Manage users and system activities.
- **Inspection History:** Access previous inspection records.
- **Confidence Score:** Displays model prediction confidence.
- **Report Generation:** Supports inspection report generation.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| API | Django REST Framework |
| Frontend | HTML, CSS, JavaScript |
| Database | PostgreSQL |
| AI/ML | Python, NumPy |
| Task Processing | Celery, Redis |
| Version Control | Git, GitHub |

## 🧠 AI Model

The project uses a trained image classification model to identify product defects.

- Model: BIT-PLATE-CV-1.0
- Input: Product inspection images
- Output: Defective or Normal
- Prediction: Confidence score and defect probability

## 👥 User Roles

1. **Admin:** Manages users and oversees the application.
2. **Engineer:** Uploads product images and performs inspections.
3. **Supervisor:** Reviews inspection results and manages inspection records.

## 📂 Project Structure

```text
Visual_Inspection/
│
├── accounts/
├── config/
├── inspections/
├── products/
├── frontend/
│   ├── templates/
│   └── static/
│       ├── css/
│       └── js/
│
├── Model/
│   ├── classifier.npz
│   ├── inference.py
│   ├── model_metadata.json
│   └── requirements.txt
│
├── Samples/
├── Validation/
├── manage.py
├── product_details.csv
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Chinmayi1912/Visual_Inspection.git
cd Visual_Inspection
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If your project uses separate requirements files, install the required dependencies for the Django application and AI model.

### 4. Configure environment variables

Create a `.env` file and configure the required database credentials and application settings.

**Do not upload your `.env` file or secret API keys to GitHub.**

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## 🔗 API Endpoints

| Endpoint | Purpose |
|---|---|
| `/accounts/login/` | User login |
| `/accounts/admin/dashboard/` | Admin dashboard |
| `/accounts/engineer/dashboard/` | Engineer dashboard |
| `/accounts/supervisor/dashboard/` | Supervisor dashboard |
| `/api/inspections/upload/` | Upload inspection images |
| `/api/inspections/my-history/` | View inspection history |
| `/api/products/` | Product information |

## 📸 Screenshots

### Dashboard
![Dashboard](dashboard.png)

### Administrator Dashboard
![Administrator](administrator.png)

### Engineer Dashboard
![Engineer](engineer.png)

### Supervisor Dashboard
![Supervisor](supervisior.png)

## 🔮 Future Enhancements

- Improve defect detection accuracy.
- Add real-time inspection capabilities.
- Enhance analytics and reporting.
- Deploy the application for public access.

## 🏆 Project Information

**Event:** MRIT Hackathon – Round 2  
**Project:** Visual Inspection System

---

*Built to make industrial quality inspection smarter, faster, and more efficient.*

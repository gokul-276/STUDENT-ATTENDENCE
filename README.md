# Student Attendance System Using Face and Voice Recognition

A production-ready, full-stack web application designed for automated biometric student attendance tracking, real-time analytics, automated parent notifications (Email & SMS via Twilio API), and report generation.

---

## 🌟 Architecture & System Modules

### **Phase 1: Dual-Biometric Core Verification**
1. **Face Detection**: OpenCV Haar Cascade Classifier (`haarcascade_frontalface_default.xml`).
2. **Face Recognition**: Local Binary Patterns Histograms (LBPH) Face Recognizer (`cv2.face.LBPHFaceRecognizer`).
3. **Voice Feature Extraction**: Mel-Frequency Cepstral Coefficients (MFCC) extracted via `librosa`.
4. **Voice Classification**: $K$-Nearest Neighbors (KNN) Classifier (`sklearn.neighbors.KNeighborsClassifier`).
5. **Biometric Workflow**:
   - Capture student face image using live webcam.
   - Detect face bounding box via Haar Cascade & recognize face using LBPH model.
   - Capture student voice audio stream & extract 13 MFCC coefficients.
   - Classify voice signature against KNN model.
   - If **both** face and voice match successfully $\rightarrow$ Mark attendance as `Present` (date, time, verified flags) and trigger **Automatic Parent Notification**.

---

### **Phase 2: Management & Analytics Modules**

#### **Module 1: Faculty Dashboard**
- **Dashboard Home**: Summary widgets (Total Students, Present Today, Absent Today, Attendance Percentage).
- **Attendance Page**: Filter daily, weekly, and monthly attendance records.
- **Search & Filters**: Search by Register Number or Name. Filter by Date, Department (CSE, ECE, EEE, MECH), Year (1st-4th), and Section (A, B).
- **Student Details**: Individual attendance percentage calculator and full chronological attendance log history.

#### **Module 2: Real-Time Attendance Analytics**
- **Chart.js Visualizations**:
  - **Pie Chart**: Present vs Absent ratio for today.
  - **Bar Chart**: Daily attendance trend over the last 7 days.
  - **Line Chart**: Monthly attendance trend percentage over time.
  - **Department-wise Bar Chart**: Attendance rate across departments.
  - **Top 10 High Attendance Students**: Leaderboard table.
  - **At-Risk Warning Table**: List of students with attendance below 75%.

#### **Module 3: Automatic Parent Notification**
- **Trigger**: Executed automatically upon marking attendance or manually via the notification portal.
- **Email**: Formatted HTML notification via SMTP.
- **SMS**: SMS notification sent to parent's mobile number via Twilio REST API.

#### **Reports & Exporting**
- Download Excel reports (`.xlsx`) generated using `openpyxl`.
- Download PDF reports (`.pdf`) generated using `reportlab`.

---

## 📁 Project Structure

```
PROJECT FINAL YEAR/
│
├── Backend/
│   ├── app.py                      # Flask app entrypoint & API Blueprint registration
│   ├── config.py                   # Environment & Database config
│   ├── database.py                 # SQLAlchemy ORM setup
│   ├── models.py                   # Normalized Database Models (Student, Attendance, Faculty)
│   ├── face_recognition_module.py  # Phase 1 Haar Cascade & LBPH Face Recognizer
│   ├── voice_recognition_module.py # Phase 1 MFCC Feature Extractor & KNN Classifier
│   ├── attendance.py               # Attendance processing core
│   ├── analytics.py                # Analytics & metrics calculation engine
│   ├── notification.py             # Parent Email (SMTP) & Twilio SMS dispatcher
│   ├── reports.py                  # Excel & PDF report generator
│   ├── seed_data.py                # Database seed script for initial Admin, Faculty & Students
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example                # Environment variables template
│   └── routes/
│       ├── auth_routes.py          # /login, /logout, /me
│       ├── student_routes.py       # GET /students, GET /students/<id>, POST /students
│       ├── attendance_routes.py    # POST /attendance/mark, GET /attendance, GET /attendance/today
│       ├── analytics_routes.py     # GET /analytics
│       ├── notification_routes.py # POST /notification/send
│       └── reports_routes.py       # GET /reports/excel, GET /reports/pdf
│
├── Frontend/                       # Vite + React.js + Bootstrap 5 + Chart.js
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── App.jsx                 # Router container & modal management
│       ├── main.jsx                # React root
│       ├── index.css               # Design system, glassmorphism & theme styles
│       ├── components/
│       │   ├── Navbar.jsx          # Top Navigation Bar
│       │   ├── Sidebar.jsx         # Left Navigation Sidebar
│       │   ├── StatCard.jsx        # Dashboard Metric Widget
│       │   ├── ProtectedRoute.jsx  # Auth guard component
│       │   └── BiometricModal.jsx  # Webcam & Voice dual-biometric scanner modal
│       ├── pages/
│       │   ├── Login.jsx           # Faculty & Admin Login Portal
│       │   ├── Dashboard.jsx       # Faculty Dashboard Home
│       │   ├── Attendance.jsx      # Daily/Weekly/Monthly Attendance Logs
│       │   ├── Analytics.jsx       # Chart.js Real-Time Analytics Page
│       │   ├── Students.jsx        # Student Directory & Attendance History
│       │   └── Reports.jsx         # PDF/Excel Export & Notification Portal
│       └── services/
│           ├── api.js              # Axios instance & Bearer Token interceptor
│           └── services.js         # API endpoint service calls
│
└── README.md                       # Complete Project Documentation
```

---

## 🗄️ Database Schema

### 1. `students` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `student_id` | Integer | Primary Key, Auto Increment | Unique Student ID |
| `register_no` | String(50) | Unique, Indexed | College Register Number |
| `name` | String(100) | Not Null | Student Full Name |
| `department` | String(50) | Not Null | Department (CSE, ECE, EEE, MECH) |
| `year` | String(20) | Not Null | Academic Year (1st, 2nd, 3rd, 4th) |
| `section` | String(10) | Not Null | Section (A, B) |
| `email` | String(100) | Not Null | Student Email Address |
| `parent_email` | String(100) | Not Null | Parent Email Address |
| `parent_phone` | String(20) | Not Null | Parent Phone Number (Twilio format) |
| `face_data` | Text | Nullable | Encoded face reference data |
| `voice_data` | Text | Nullable | Encoded voice MFCC vector |
| `created_at` | DateTime | Default UTC | Registration timestamp |

### 2. `attendance` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `attendance_id` | Integer | Primary Key, Auto Increment | Unique Record ID |
| `student_id` | Integer | Foreign Key (`students.student_id`) | Student Reference |
| `date` | String(10) | Not Null, Indexed | Date (`YYYY-MM-DD`) |
| `time` | String(8) | Not Null | Time (`HH:MM:SS`) |
| `status` | String(20) | Not Null, Default 'Present' | `Present` or `Absent` |
| `face_verified` | Boolean | Default True | Face verification flag |
| `voice_verified` | Boolean | Default True | Voice verification flag |

### 3. `faculty` Table
| Column | Type | Constraints | Description |
|---|---|---|---|
| `faculty_id` | Integer | Primary Key, Auto Increment | Unique Faculty ID |
| `username` | String(50) | Unique, Not Null | Login Username |
| `password_hash` | String(255)| Not Null | Werkzeug Hashed Password |
| `full_name` | String(100) | Not Null | Faculty Member Name |
| `role` | String(20) | Default 'Faculty' | Role (`Admin` or `Faculty`) |

---

## 🛠️ Installation & Setup Instructions

### Prerequisites
- **Python**: 3.9 or higher
- **Node.js**: 18.0 or higher (with `npm`)

### 1. Backend Setup
```bash
# Navigate to Backend folder
cd Backend

# Create a Python Virtual Environment
python -m venv venv

# Activate Virtual Environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install Dependencies
pip install -r requirements.txt

# Seed Database with Admin, Faculty & Sample Students
python seed_data.py

# Start Flask Backend Server
python app.py
```
Backend will run at: `http://localhost:5000`

---

### 2. Frontend Setup
```bash
# Open a new terminal and navigate to Frontend folder
cd Frontend

# Install Dependencies
npm install

# Start Vite Development Server
npm run dev
```
Frontend will run at: `http://localhost:3000`

---

## 🔑 Default Login Credentials

| Role | Username | Password |
|---|---|---|
| **Admin** | `admin` | `admin123` |
| **Faculty** | `faculty` | `faculty123` |

---

## 📡 REST API Reference

| Endpoint | Method | Description |
|---|---|---|
| `/api/login` | `POST` | Authenticate Faculty/Admin user & receive JWT token |
| `/api/logout` | `POST` | Logout session |
| `/api/me` | `GET` | Get current logged-in user profile |
| `/api/attendance/mark` | `POST` | Process dual biometrics (Face + Voice), mark attendance & notify parent |
| `/api/attendance` | `GET` | Fetch daily, weekly, or monthly attendance logs with filters |
| `/api/attendance/today` | `GET` | Fetch today's live attendance log |
| `/api/students` | `GET` | Fetch list of registered students with search & filter |
| `/api/students/<id>` | `GET` | Fetch detailed student profile & attendance history |
| `/api/students` | `POST` | Add/Register new student |
| `/api/analytics` | `GET` | Fetch summary metrics & Chart.js datasets |
| `/api/reports/excel` | `GET` | Download formatted Excel attendance report |
| `/api/reports/pdf` | `GET` | Download formatted PDF attendance report |
| `/api/notification/send` | `POST` | Manually dispatch parent Email & SMS notification |

---

## ⚙️ Environment Variables (`.env`)

Copy `Backend/.env.example` to `Backend/.env` to configure live credentials:
```env
SECRET_KEY=your_secret_jwt_key
DATABASE_URI=sqlite:///attendance.db

# Email SMTP Setup (Optional for live emails)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
SENDER_EMAIL=your_email@gmail.com

# Twilio SMS Setup (Optional for live SMS)
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=+1234567890
```
*(If credentials are omitted, system automatically operates in simulated dry-run mode for notifications).*

---

## 🏆 Summary of Features Completed
- ✅ **Phase 1 Dual-Biometrics**: Haar Cascade Face Detection, LBPH Face Recognizer, MFCC Voice Feature Extractor, KNN Classifier.
- ✅ **Module 1 Faculty Dashboard**: Total, Present Today, Absent Today, Attendance %, Daily/Weekly/Monthly logs, Search by Reg No / Name, Filters by Date/Dept/Year/Sec.
- ✅ **Module 2 Real-Time Analytics**: Chart.js Pie, Bar, Line charts, Department breakdown, Top 10 students, At-Risk (<75%) warning list.
- ✅ **Module 3 Automatic Notifications**: Automated Parent Email & Twilio SMS for Present and Absent status.
- ✅ **Normalized Database**: SQLite / MySQL schemas for Students, Attendance, and Faculty.
- ✅ **Security**: Password hashing (`werkzeug.security`), JWT session tokens, ORM SQL injection prevention.
- ✅ **Reports**: Downloadable Excel (`openpyxl`) & PDF (`reportlab`) reports.

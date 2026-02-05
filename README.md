# CareerHub AI - Resume Builder Platform

A comprehensive platform for students and professionals to build resumes, analyze them with AI, and discover hackathons. This project uses a Flask backend with a MySQL database.

## 🚀 Features
- **Resume Creator**: Interactive builder with "Save to Cloud" functionality.
- **User System**: Registration and Login authenticating against MySQL.
- **Events Hub**: Clean interface for exploring hackathons and workshops.
- **Tech Stack Analysis**: Tools to analyze skill gaps.

## 🛠️ Tech Stack
- **Frontend**: HTML5, TailwindCSS, Vanilla JS
- **Backend**: Python (Flask)
- **Database**: MySQL

## 📋 Prerequisites
Before you begin, ensure you have:
1.  **Python 3.x** installed.
2.  **MySQL Server** installed and running (e.g., via XAMPP, WAMP, or standalone).

## ⚙️ Visual Studio Code Setup (Recommended)

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/mandadisakethreddy-cmd/project1.git
    cd project1
    ```

2.  **Configure Database**
    - Open `database.py`.
    - Update the `password` field in the `get_db_connection` function if your MySQL password is not `12345`.
    - *Note:* The app will automatically create the `resume_builder` database and tables on the first run.

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Application**
    ```bash
    python app.py
    ```

5.  **Usage**
    - Open your browser to: [http://localhost:5000/home.html](http://localhost:5000/home.html)
    - Register a new account to start saving resumes!

## 🤝 Contributing
1.  Fork the repository.
2.  Create a feature branch (`git checkout -b feature/NewFeature`).
3.  Commit your changes.
4.  Push to the branch (`git push origin feature/NewFeature`).
5.  Open a Pull Request.

---
&copy; 2026 CareerHub AI

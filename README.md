# 🚀 FastAPI Analytics Link Shortener

A high-performance URL shortener built with **FastAPI**, featuring real-time analytics and interactive data visualization.

## ✨ Key Features
- **Smart De-duplication**: Normalizes URLs (removes `www`, trailing slashes) to prevent redundant database entries.
- **Advanced Analytics**: Tracks visitor's country and browser type without external dependencies.
- **Interactive Dashboard**: Visualizes traffic data using **Chart.js** (Bar & Doughnut charts).
- **One-Click Copy**: Integrated Clipboard API for a seamless user experience.
- **Clean Architecture**: Backend powered by SQLAlchemy and SQLite.

## 🛠 Tech Stack
- **Backend**: Python 3.x, FastAPI, SQLAlchemy
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Visualization**: Chart.js
- **Server**: Uvicorn

## 🚀 Quick Start

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/AminiNegar/Link-Shortener.git](https://github.com/AminiNegar/Link-Shortener.git)
   cd Link-Shortener

2.Install dependencies:

Bash
pip install fastapi uvicorn sqlalchemy

3.Run the application:

Bash
uvicorn main:app --reload
Access the dashboard at http://localhost:8000.

👩‍💻 Developer
Negar Amini .

# StadiumIQ — FIFA World Cup 2026 AI Assistant ⚽

StadiumIQ is a production-quality, AI-powered multi-persona assistant built for FIFA World Cup 2026. It serves fans, volunteers, and stadium staff with tailored functionalities, fully powered by **Google Gemini 1.5 Flash**. 

## 📸 Application Screenshot

<!-- POST YOUR SCREENSHOT OF THE HOMEPAGE HERE -->
![StadiumIQ Homepage](screenshot.png)

---

## 🚀 Features

- **Fan Assistant:** Interactive stadium maps, real-time transport advice, and ADA accessibility guides.
- **Volunteer Portal:** AI-generated shift briefings, protocols, and task summaries.
- **Staff Operations:** Real-time crowd density heatmaps and AI-guided incident response management.
- **Multi-language Support:** Instantly translates across English, Spanish, French, Arabic, and Portuguese.

---

## 💻 Tech Stack

- **Frontend:** React 18, Vite, Tailwind CSS, Framer Motion, Recharts
- **Backend:** FastAPI (Python 3.11), Pydantic
- **AI:** Google Gemini API (gemini-1.5-flash)
- **Testing:** Playwright

---

## 🛠️ Local Setup Instructions

### 1. Backend (FastAPI)
1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment (Requires Python 3.11/3.12):
   ```bash
   # Windows PowerShell
   py -3.11 -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure Environment Variables:
   Open the `backend/.env` file and replace the placeholder with your actual Gemini API Key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   FRONTEND_URL=http://localhost:5173
   PORT=8000
   ```
5. Run the server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

### 2. Frontend (React/Vite)
1. Open a *new* terminal and navigate to the `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install Node dependencies:
   ```bash
   npm install
   ```
3. Configure Environment Variables:
   Open `frontend/.env` (ensure it points to your local backend):
   ```env
   VITE_API_URL=http://localhost:8000
   ```
4. Start the development server:
   ```bash
   npm run dev
   ```

---

## 🌐 Deployment Guide (Vercel & Render)

Follow these steps exactly to deploy for your hackathon submission.

### Backend Deployment (Render)
Render allows you to host the FastAPI Python backend for free.
1. Create a free account at [Render.com](https://render.com/).
2. Click **New +** and select **Web Service**.
3. Connect your GitHub account and select this repository (`google_prompt_wars_04`).
4. Configure the Web Service:
   - **Name:** `stadiumiq-backend` (or whatever you prefer)
   - **Root Directory:** `backend`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Scroll down to **Environment Variables** and add:
   - `GEMINI_API_KEY` = `[Your Gemini API Key]`
   - `PYTHON_VERSION` = `3.11.9`
6. Click **Deploy Web Service**.
7. *Wait for the deployment to finish, and copy the deployed URL (e.g., `https://stadiumiq-backend.onrender.com`).*

### Frontend Deployment (Vercel)
Vercel is the best place to host the React/Vite frontend.
1. Create a free account at [Vercel.com](https://vercel.com/).
2. Click **Add New...** -> **Project**.
3. Import your GitHub repository (`google_prompt_wars_04`).
4. Configure the Project:
   - **Project Name:** `stadiumiq-frontend`
   - **Framework Preset:** `Vite`
   - **Root Directory:** `frontend` (Click edit and select the frontend folder).
5. Open the **Environment Variables** tab and add:
   - `VITE_API_URL` = `[Your Render Backend URL]` *(Example: `https://stadiumiq-backend.onrender.com` — **Do NOT include a trailing slash / at the end**)*
6. Click **Deploy**.
7. Once successfully deployed, click **Continue to Dashboard** and visit your live URL!

---

## ⚠️ Important Configuration Link
After both are deployed, **you must go back to your Render Dashboard**:
1. Open your backend service on Render.
2. Go to **Environment**.
3. Add a new variable: `FRONTEND_URL` and set it to your Vercel URL (e.g., `https://stadiumiq-frontend.vercel.app`).
4. This ensures your FastAPI CORS settings allow your Vercel frontend to talk to the backend!

Good luck with the hackathon submission! 🚀
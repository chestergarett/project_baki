# Project Baki 🥋 AI Personal Trainer

An intelligent full-stack AI Personal Trainer web app. Powered by **FastAPI** (Python), **Google Gemini 1.5 Pro** (for advanced multimodal memory and reasoning), and **React/Vite** (for a gorgeous dark-theme frontend UI).

## Architecture Approach
- Built **API-first**: You can easily point an iOS or React Native app directly to the FastAPI server in Phase 2.
- **Frontend**: Vite React SPA focused on premium dark-mode visuals using raw Vanilla CSS (micro-animations, glassmorphism hints).
- **Backend**: FastAPI with async route execution for fast AI responses.
- **State/Memory**: Stores context for handstand progressions, meal logs, and workout routines.

---

## 🏃‍♂️ Getting Started (Phase 1)

Follow these steps to run your AI trainer locally.

### 1. Setup Backend (FastAPI + Gemini)
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate your python virtual environment (if you haven't yet!):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install fastapi uvicorn google-genai python-dotenv pydantic
   ```
4. Configure Secrets:
   Open `backend/.env` and replace `your_gemini_api_key_here` with your actual Google AI Studio key!
5. Start the API Server:
   ```bash
   uvicorn main:app --reload
   ```

### 2. Setup Frontend (React/Vite)
1. Open a new terminal tab and navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install frontend dependencies (ensure react-markdown is installed!):
   ```bash
   npm install
   npm install react-markdown
   ```
3. Start the Web App:
   ```bash
   npm run dev
   ```

The application will start at `http://localhost:5173/`. Once your API key is in, you can start asking Baki for handstand progression steps, boxing critiques, or meal validations!

---

### Phase 2 & 3 Plans
Next, you will hook up the `Supabase` pgvector database to ensure Baki remembers everything from Day 1 to Day 365, and configure Google Cloud Storage for uploading your sparring videos directly to the UI.

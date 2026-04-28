# Neuro Cognitive App

This project is a full-stack application for neurocognitive questionnaire data collection, analysis, and prediction. It includes a Python backend (API, ML, preprocessing) and a React frontend.

## Project Structure

```
neuro_cognitive_app/
├── backend/
│   ├── api/                # FastAPI route handlers
│   ├── models/             # Data models
│   ├── preprocessing/      # Data preprocessing scripts/configs
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Business logic
│   ├── utils/              # Utility modules
│   └── main.py             # FastAPI app entrypoint
├── ml/
│   ├── data/               # Data and synthetic data scripts
│   ├── notebooks/          # Jupyter notebooks
│   ├── models/             # Saved ML models
│   ├── experiments/        # Experiment logs
│   └── train_questionnaire.py # ML training script
├── frontend/
│   ├── public/             # Static files (index.html)
│   ├── src/
│   │   ├── api/            # API utilities
│   │   ├── components/     # React components
│   │   └── pages/          # React pages
│   └── package.json        # Frontend dependencies
├── docs/                   # Documentation
├── .gitignore
└── README.md
```

## Backend
- **Framework:** FastAPI
- **Run:**
  ```sh
  uvicorn backend.main:app --reload
  ```
- **Dependencies:** See `backend/requirements.txt`

## ML
- **Scripts:** Data generation, training, and experiments in `ml/`
- **Run training:**
  ```sh
  python ml/train_questionnaire.py
  ```

## Frontend
- **Framework:** React (with Create React App)
- **Run:**
  ```sh
  cd frontend
  npm install
  npm start
  ```
- **Tailwind CSS:**
  - Install: `npm install -D tailwindcss postcss autoprefixer`
  - Init: `npx tailwindcss init -p`

## API Example
- Get questionnaire definition:
  ```sh
  curl http://127.0.0.1:8000/api/questionnaire/definition
  ```

## Notes
- Ensure Python and Node.js are installed.
- If you encounter missing module errors, try deleting `node_modules` and reinstalling dependencies.
- For Tailwind CLI issues, check your npm global path or use `npx tailwindcss.cmd` on Windows.

---

For more details, see the `docs/` folder.

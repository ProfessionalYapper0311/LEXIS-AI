from pathlib import Path

# Lexis project scaffold.
# Safe to run multiple times: existing files are never overwritten.

FOLDERS = [
    # FastAPI application
    "app",
    "app/api",
    "app/api/routes",
    "app/services",
    "app/models",
    "app/db",

    # Independent application modules
    "agents",
    "rag",
    "ingestion",
    "worker",

    # React dashboard
    "dashboard",
    "dashboard/src",
    "dashboard/src/components",
    "dashboard/src/pages",
    "dashboard/src/services",
    "dashboard/public",

    # Infrastructure, scripts, tests and documentation
    "infra",
    "infra/docker",
    "infra/aws",
    "scripts",
    "tests",
    "tests/unit",
    "tests/integration",
    "docs",

    # CI/CD
    ".github",
    ".github/workflows",
]

FILES = [
    # Root
    "README.md",
    ".gitignore",
    ".env.example",
    "requirements.txt",
    "requirements-dev.txt",
    "Dockerfile",
    "docker-compose.yml",

    # FastAPI
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/dependencies.py",
    "app/api/__init__.py",
    "app/api/routes/__init__.py",
    "app/api/routes/health.py",
    "app/api/routes/contracts.py",
    "app/api/routes/analysis.py",
    "app/services/__init__.py",
    "app/services/contract_service.py",
    "app/models/__init__.py",
    "app/models/schemas.py",
    "app/db/__init__.py",
    "app/db/connection.py",

    # Agents
    "agents/__init__.py",
    "agents/state.py",
    "agents/liability.py",
    "agents/data_privacy.py",
    "agents/payment_terms.py",
    "agents/legal_counsel.py",
    "agents/graph.py",

    # RAG
    "rag/__init__.py",
    "rag/embeddings.py",
    "rag/vector_store.py",
    "rag/retriever.py",
    "rag/prompts.py",

    # Ingestion
    "ingestion/__init__.py",
    "ingestion/parser.py",
    "ingestion/cleaner.py",
    "ingestion/clause_splitter.py",
    "ingestion/pipeline.py",

    # Background worker
    "worker/__init__.py",
    "worker/tasks.py",
    "worker/worker.py",

    # React + Vite dashboard
    "dashboard/package.json",
    "dashboard/index.html",
    "dashboard/src/main.tsx",
    "dashboard/src/App.tsx",
    "dashboard/src/index.css",

    # Infrastructure and scripts
    "infra/schema.sql",
    "infra/docker/README.md",
    "infra/aws/README.md",
    "scripts/init_db.py",
    "scripts/seed_policy_library.py",

    # Tests
    "tests/__init__.py",
    "tests/unit/__init__.py",
    "tests/unit/test_ingestion.py",
    "tests/unit/test_rag.py",
    "tests/unit/test_agents.py",
    "tests/integration/__init__.py",
    "tests/integration/test_api.py",

    # Documentation and CI/CD
    "docs/ARCHITECTURE.md",
    "docs/SETUP.md",
    ".github/workflows/ci.yml",
    ".github/workflows/deploy.yml",
]

DEFAULT_CONTENT = {
    ".gitignore": """# Python
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
.mypy_cache/
.venv/
venv/

# Secrets and local configuration
.env
.env.*
!.env.example

# Frontend
dashboard/node_modules/
dashboard/dist/
dashboard/.vite/

# IDE / OS
.vscode/
.idea/
.DS_Store
Thumbs.db

# Logs and generated files
*.log
uploads/
artifacts/
""",
    ".env.example": """# Application
APP_ENV=development
APP_NAME=Lexis
APP_HOST=0.0.0.0
APP_PORT=8000

# Google Gemini
GEMINI_API_KEY=
GEMINI_MODEL=

# PostgreSQL
DATABASE_URL=postgresql://postgres:password@localhost:5432/lexis

# AWS
AWS_REGION=ap-south-1
S3_BUCKET_NAME=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=

# Optional: set only when enabling a background queue
REDIS_URL=redis://localhost:6379/0
""",
    "dashboard/package.json": """{
  "name": "lexis-dashboard",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0"
  },
  "devDependencies": {
    "@types/react": "^19.0.0",
    "@types/react-dom": "^19.0.0",
    "@vitejs/plugin-react": "^4.3.4",
    "typescript": "~5.7.2",
    "vite": "^6.0.5"
  }
}
""",
    "dashboard/index.html": """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Lexis — Contract Review</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
""",
    "dashboard/src/main.tsx": """import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
""",
    "dashboard/src/App.tsx": """import React from "react";

function App() {
  return (
    <main>
      <h1>Lexis</h1>
      <p>AI Contract Review &amp; Compliance Risk Platform</p>
    </main>
  );
}

export default App;
""",
    "dashboard/src/index.css": """* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Inter, system-ui, sans-serif;
}
""",
    "README.md": """# Lexis

AI Contract Review & Compliance Risk Platform.

## Project modules

- `app/` — FastAPI application and HTTP routes
- `agents/` — LangGraph specialist agents and Legal Counsel
- `rag/` — embeddings, vector retrieval and prompts
- `ingestion/` — contract and policy document processing
- `worker/` — background analysis jobs
- `dashboard/` — React + TypeScript + Vite application
- `infra/` — database schema, Docker and AWS infrastructure
- `tests/` — unit and integration tests

See `docs/SETUP.md` for local setup instructions.
""",
    "docs/ARCHITECTURE.md": """# Lexis Architecture

Add the system architecture, component responsibilities and data flows here.
""",
    "docs/SETUP.md": """# Local Setup

1. Create and activate a Python virtual environment.
2. Install `requirements.txt` and `requirements-dev.txt`.
3. Copy `.env.example` to `.env` and fill in local credentials.
4. Start PostgreSQL with the pgvector extension.
5. Install dashboard dependencies with `npm install` inside `dashboard/`.
6. Start the API and dashboard in separate terminals.

Detailed setup instructions will be added as the project is implemented.
""",
    "infra/docker/README.md": """# Docker

Docker configuration and supporting files will live here.
""",
    "infra/aws/README.md": """# AWS

AWS deployment configuration and infrastructure notes will live here.
""",
}

def create_structure():
    root = Path(__file__).resolve().parent

    created_dirs = 0
    created_files = 0
    existing_files = 0

    for folder in FOLDERS:
        path = root / folder
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            created_dirs += 1

    for filename in FILES:
        path = root / filename
        path.parent.mkdir(parents=True, exist_ok=True)

        if path.exists():
            existing_files += 1
            continue

        content = DEFAULT_CONTENT.get(filename)
        if content is None:
            path.touch()
        else:
            path.write_text(content, encoding="utf-8")

        created_files += 1

    print("Lexis project structure is ready.")
    print(f"Directories created: {created_dirs}")
    print(f"Files created:       {created_files}")
    print(f"Existing files kept: {existing_files}")
    print(f"Project location:    {root}")

if __name__ == "__main__":
    create_structure()

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Government Procurement Audit System (政府采购审计系统) - A Vue 3 + Python desktop application for auditing government procurement documents. Uses DeepSeek AI API for intelligent compliance checking.

## Commands

```bash
# Frontend development (Vue 3 + Vite)
cd bidreport
npm install
npm run dev          # Start dev server at http://localhost:5173
npm run build        # Build for production
npm run preview      # Preview production build

# Desktop app (PySide6)
python bid/first.py  # Launch desktop wrapper (opens browser)
```

## Architecture

```
bid-project/
├── bidreport/               # Vue 3 frontend
│   ├── src/
│   │   ├── main.js         # Vue app entry
│   │   ├── App.vue         # Root component + nav
│   │   ├── router/        # Vue Router config
│   │   └── views/
│   │       ├── Home.vue    # Main audit page (file upload + results)
│   │       └── Docs.vue    # Policy knowledge base
│   └── package.json
├── bid/
│   └── first.py            # PySide6 desktop wrapper
├── audit.py                # Legacy PySide2 audit code
├── md/                     # Policy documents (40+ files)
└── .env                    # DeepSeek API configuration
```

## Key Details

- **Frontend**: Vue 3 with Vue Router, styled with custom CSS
- **Desktop**: PySide6 (not PySide2) for GUI wrapper
- **AI Backend**: DeepSeek API (see .env for credentials)
- **Supported file types**: PDF, DOC, DOCX (max 10MB)
- **Routes**: `/` (audit), `/docs` (policy knowledge base)

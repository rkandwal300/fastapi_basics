folder structure
books_dot/
│
├── app/
│   ├── main.py
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       │   └── books.py
│   │       └── router.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── constants.py
│   │
│   ├── db/
│   │   ├── session.py
│   │   └── base.py
│   │
│   ├── models/
│   │   └── book.py
│   │
│   ├── schemas/
│   │   └── book.py
│   │
│   ├── repositories/
│   │   └── book_repository.py
│   │
│   ├── services/
│   │   └── book_service.py
│   │
│   ├── dependencies/
│   │   └── auth.py
│   │
│   └── exceptions/
│       └── custom_exceptions.py
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── alembic/
│
├── .env
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
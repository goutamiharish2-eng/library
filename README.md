# Library Management System

## Problem Statement
ABC Engineering College manages a library with hundreds of books across categories such as Programming, Artificial Intelligence, Data Science, Mathematics, Electronics, and Management. The librarian needs a simple web-based tool to add books, view records, and summarize inventory without using spreadsheets manually.

## Features Implemented
- Add new books with title, author, category, and available copies
- View all book records in a tabular format
- Display total available books
- Identify the most available book
- Show category-wise inventory summary
- Store data in SQLite database

## Database Design
The application uses SQLite with a table named `books`.

Schema:
- `book_id` INTEGER PRIMARY KEY AUTOINCREMENT
- `book_title` TEXT NOT NULL
- `author_name` TEXT NOT NULL
- `category` TEXT NOT NULL
- `available_copies` INTEGER NOT NULL

## Setup Instructions
1. Create a virtual environment:
   `python -m venv .venv`
2. Activate the environment:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run the app:
   `streamlit run app.py`

## Screenshots
Add screenshots here after running the project locally.

## Prompts Used
1. Requirement generation for the library management system
2. Database design for SQLite and books table
3. Application development using Streamlit
4. Testing and validation of database logic

## Testing Performed
- Database table creation test
- Insert and summary logic test
- Verification of total and category summaries

## Learning Outcomes
- Learned SQLite schema design and database operations
- Built a Streamlit interface for CRUD-like inventory tracking
- Applied summary analytics to library inventory systems
- Practiced Git workflow and version control

## Git Operations
Commands performed:
- `git init`
- `git add .`
- `git commit -m "Initial project setup"`
- `git checkout -b feature/category-summary`
- `git push origin feature/category-summary`

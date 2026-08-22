# Library Management System Project Report

## 1. Problem Statement
ABC Engineering College has a library with a large collection of books spread across different categories such as Programming, Artificial Intelligence, Data Science, Mathematics, Electronics, and Management. The current process depends on manual spreadsheet maintenance, which makes it difficult for librarians to:

- add new books quickly,
- track available copies,
- identify inventory issues,
- generate category-wise summaries,
- monitor the most stocked books in the library.

This creates inefficiencies in book management and makes reporting time-consuming. A simple and effective library management application is needed to automate these activities and improve the overall library workflow.

## 2. Objective
The main objective of this project is to build a simple Library Management System using Python, Streamlit, and SQLite that allows the librarian to:

- add book records,
- view all available books,
- calculate total books available,
- determine the most available book,
- view category-wise inventory distribution.

## 3. Features Implemented
The application includes the following features:

- Add Book: allows users to enter book title, author name, category, and available copies.
- View Books: displays all books stored in the database in a table format.
- Total Books: gives the total number of available copies across all books.
- Most Available Book: identifies the title with the highest number of available copies.
- Category Summary: shows inventory distribution grouped by category using a bar chart and summary table.
- SQLite Storage: stores the library data in a persistent database named `library.db`.

## 4. Tools and Technologies Used
- Python
- Streamlit
- SQLite
- Virtual Environment
- Git
- Pytest for validation

## 5. Database Design
The project uses SQLite database and a table named `books`.

### Schema

| Column Name | Data Type | Description |
| --- | --- | --- |
| book_id | INTEGER | Primary key, auto-incremented |
| book_title | TEXT | Title of the book |
| author_name | TEXT | Name of the author |
| category | TEXT | Book category |
| available_copies | INTEGER | Number of copies available |

### SQL Table Definition
```sql
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_title TEXT NOT NULL,
    author_name TEXT NOT NULL,
    category TEXT NOT NULL,
    available_copies INTEGER NOT NULL CHECK (available_copies >= 0)
);
```

## 6. Application Workflow
The workflow of the application is as follows:

1. The database is initialized automatically when the app starts.
2. The librarian opens the Streamlit web interface.
3. They choose the Add Book form to insert a new book record.
4. They can view all books in the database on the View Books page.
5. The Summary page calculates key metrics such as total copies, most available book, and category summary.

## 7. Screenshots from Localhost
The application was run locally using Streamlit. The following screenshots are expected evidence for the submission:

- Screenshot 1: SQLite database successfully created
- Screenshot 2: Record added successfully
- Screenshot 3: View records page
- Screenshot 4: Summary calculation page
- Screenshot 5: Category-wise summary page
- Screenshot 6: Git branch creation
- Screenshot 7: Git push status (or remote push attempt outcome)

### Screenshot Capture Instructions
1. Start the app using:
   ```powershell
   streamlit run app.py
   ```
2. Open the localhost URL shown in the terminal (usually http://localhost:8501).
3. Capture the Add Book form, View Books table, and Summary dashboard.
4. Save screenshots in a dedicated folder such as `screenshots/`.
5. Include them in the final report or presentation.

> This project was validated locally with the app running successfully on localhost:8501.

## 8. Prompts Used
The following prompts were used during project development:

1. Requirement Generation Prompt: "Create a Library Management System for ABC Engineering College using Python, Streamlit, SQLite, and Git."
2. Database Design Prompt: "Design a SQLite database with a books table containing book_id, book_title, author_name, category, and available_copies."
3. Application Development Prompt: "Build a Streamlit library app with Add Book, View Books, and Summary pages."
4. Testing Prompt: "Write test cases to validate database creation, insertion, and summary calculations."
5. Documentation Prompt: "Prepare a project report with problem statement, features, database design, testing, learning outcomes, and Git operations."

## 9. Testing Performed
The application logic was validated using Pytest.

### Tests Conducted
- Creation of the `books` table in SQLite
- Insertion of multiple book records
- Calculation of total available copies
- Determination of the most available book
- Category-wise summary generation

### Command Used
```powershell
d:/Library_management/.venv/Scripts/python.exe -m pytest -q
```

### Result
```text
2 passed in 0.35s
```

## 10. Learning Outcomes
This project helped in developing practical skills in:

- SQLite database design and table creation
- Python-based application development
- Streamlit UI implementation for a library dashboard
- Data aggregation and summary calculations
- Unit testing and validation of application logic
- Version control using Git and branch management

## 11. Git Operation Summary
The repository was created and maintained using Git. The required workflow was followed as closely as possible:

### Commands Used
```bash
git init
git add .
git commit -m "Add library management app"
git checkout -b feature/category-summary
```

### Local Status
- Repository initialized successfully
- Feature branch created: `feature/category-summary`
- Commit created successfully: `d10390a`

### Push Result
The final push to the remote repository was attempted, but GitHub returned a permission error:

```text
remote: Permission to goutamiharish2-eng/Lib_management.git denied to goutamich-droid.
fatal: unable to access 'https://github.com/goutamiharish2-eng/Lib_management.git/': The requested URL returned error: 403
```

This means the local branch and commit exist, but remote push requires the correct repository permission or a fork with access.

## 12. Conclusion
The Library Management System successfully demonstrates how a simple web-based application can help manage library inventory efficiently. The project satisfies the required functionality by combining SQLite storage with a Streamlit interface and uses Git for version control. It provides a scalable foundation for further enhancement such as issuing books, returning books, searching by category, and managing student records.

import sqlite3
from pathlib import Path

import streamlit as st


DB_PATH = "library.db"


def init_db(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_title TEXT NOT NULL,
            author_name TEXT NOT NULL,
            category TEXT NOT NULL,
            available_copies INTEGER NOT NULL CHECK (available_copies >= 0)
        )
        """
    )
    conn.commit()
    conn.close()


def insert_book(db_path: str, book_title: str, author_name: str, category: str, available_copies: int):
    conn = sqlite3.connect(db_path)
    conn.execute(
        "INSERT INTO books (book_title, author_name, category, available_copies) VALUES (?, ?, ?, ?)",
        (book_title, author_name, category, available_copies),
    )
    conn.commit()
    conn.close()


def fetch_books(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT book_id, book_title, author_name, category, available_copies FROM books ORDER BY book_id"
    ).fetchall()
    conn.close()
    return rows


def get_total_books(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    total = conn.execute("SELECT COALESCE(SUM(available_copies), 0) FROM books").fetchone()[0]
    conn.close()
    return total


def get_most_available_book(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    row = conn.execute(
        "SELECT book_title, SUM(available_copies) AS total_copies FROM books GROUP BY book_title ORDER BY total_copies DESC, book_title ASC LIMIT 1"
    ).fetchone()
    conn.close()
    return row if row else ("No books available", 0)


def get_category_summary(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT category, SUM(available_copies) AS copies FROM books GROUP BY category ORDER BY copies DESC"
    ).fetchall()
    conn.close()
    return {category: copies for category, copies in rows}


def add_sample_data(db_path: str = DB_PATH):
    conn = sqlite3.connect(db_path)
    existing = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    if existing == 0:
        sample_books = [
            ("Python Programming", "John Smith", "Programming", 12),
            ("Data Science Essentials", "Alice Brown", "Data Science", 8),
            ("Machine Learning Basics", "Bob White", "Artificial Intelligence", 10),
            ("Discrete Mathematics", "Carol Green", "Mathematics", 6),
            ("Digital Electronics", "David King", "Electronics", 7),
            ("Business Strategy", "Evelyn Hall", "Management", 9),
        ]
        conn.executemany(
            "INSERT INTO books (book_title, author_name, category, available_copies) VALUES (?, ?, ?, ?)",
            sample_books,
        )
    conn.commit()
    conn.close()


def main():
    st.set_page_config(page_title="Library Management System", page_icon="📚", layout="wide")
    st.title("📚 Library Management System")

    init_db(DB_PATH)
    add_sample_data(DB_PATH)

    menu = st.sidebar.radio("Navigation", ["Add Book", "View Books", "Summary"])

    if menu == "Add Book":
        st.header("Add New Book")
        with st.form("book_form"):
            book_title = st.text_input("Book Title")
            author_name = st.text_input("Author Name")
            category = st.selectbox(
                "Category",
                [
                    "Programming",
                    "Artificial Intelligence",
                    "Data Science",
                    "Mathematics",
                    "Electronics",
                    "Management",
                ],
            )
            available_copies = st.number_input("Available Copies", min_value=0, step=1)
            submitted = st.form_submit_button("Add Book")

        if submitted:
            if not book_title.strip() or not author_name.strip():
                st.warning("Please enter both book title and author name.")
            else:
                insert_book(DB_PATH, book_title.strip(), author_name.strip(), category, int(available_copies))
                st.success("Book added successfully!")
                st.rerun()

    elif menu == "View Books":
        st.header("Available Books")
        rows = fetch_books(DB_PATH)
        if not rows:
            st.info("No books found in the library.")
        else:
            st.dataframe(
                [
                    {
                        "Book ID": row[0],
                        "Title": row[1],
                        "Author": row[2],
                        "Category": row[3],
                        "Available Copies": row[4],
                    }
                    for row in rows
                ],
                use_container_width=True,
            )

    else:
        st.header("Library Summary")
        total_books = get_total_books(DB_PATH)
        most_available_book, most_copies = get_most_available_book(DB_PATH)
        category_summary = get_category_summary(DB_PATH)

        col1, col2 = st.columns(2)
        col1.metric("Total Books Available", total_books)
        col2.metric("Most Available Book", most_available_book if most_available_book else "N/A")

        st.subheader("Category-wise Inventory")
        if category_summary:
            st.bar_chart(category_summary)
            st.table({"Category": list(category_summary.keys()), "Copies": list(category_summary.values())})
        else:
            st.info("No category data available yet.")


if __name__ == "__main__":
    main()

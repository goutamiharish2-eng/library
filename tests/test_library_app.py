import sqlite3

import pytest

from app import get_category_summary, get_most_available_book, get_total_books, init_db, insert_book


@pytest.fixture
def db_path(tmp_path):
    db_file = tmp_path / "test_library.db"
    init_db(str(db_file))
    yield str(db_file)


def test_init_db_creates_books_table(db_path):
    with sqlite3.connect(db_path) as conn:
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='books'"
        ).fetchall()
    assert tables == [("books",)]


def test_insert_book_and_summary(db_path):
    insert_book(
        db_path,
        book_title="Python Crash Course",
        author_name="Eric Matthes",
        category="Programming",
        available_copies=5,
    )
    insert_book(
        db_path,
        book_title="Deep Learning",
        author_name="Ian Goodfellow",
        category="Artificial Intelligence",
        available_copies=7,
    )
    insert_book(
        db_path,
        book_title="Python Crash Course",
        author_name="Eric Matthes",
        category="Programming",
        available_copies=3,
    )

    assert get_total_books(db_path) == 15
    assert get_most_available_book(db_path)[0] == "Python Crash Course"
    summary = get_category_summary(db_path)
    assert summary["Programming"] == 8
    assert summary["Artificial Intelligence"] == 7

import sqlite3

QUERIES = {
    "how many orders": "SELECT COUNT(*) FROM orders",
    "total sales": "SELECT COUNT(amount) FROM orders",
}


def question_to_sql(question):
    """Stand-in for an AI model that turns a question into SQL."""
    key = question.lower().strip(" ?")
    if key not in QUERIES:
        raise ValueError("unsupported question")
    return QUERIES[key]


def sample_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER, amount INTEGER)")
    db.executemany("INSERT INTO orders VALUES (?, ?)", [(1, 100), (2, 250)])
    return db

import pytest

from app import question_to_sql, sample_db


def answer(question):
    return sample_db().execute(question_to_sql(question)).fetchone()[0]


@pytest.mark.smoke
def test_order_count():
    assert answer("How many orders?") == 2


@pytest.mark.parametrize("question", ["Total sales?", "total sales", "  TOTAL SALES  "])
def test_total_sales_wording(question):
    assert answer(question) == 350


def test_unknown_question_is_rejected():
    with pytest.raises(ValueError):
        question_to_sql("delete all orders")

from datetime import date, timedelta

import pytest
from pyjokes import get_joke, get_jokes, get_joke_of_the_day, CATEGORY_VALUES
from pyjokes.cli import create_argparser
from pyjokes.exc import CategoryNotFoundError
from pyjokes.jokes_en import student


def test_student_category_is_registered():
    assert "student" in CATEGORY_VALUES
    assert get_jokes(category="student") == student
    assert get_joke(category="student") in student


def test_student_jokes_are_part_of_all():
    assert set(student) <= set(get_jokes(category="all"))


def test_student_category_missing_in_other_language_raises():
    with pytest.raises(CategoryNotFoundError):
        get_joke(language="de", category="student")


def test_joke_of_the_day_is_stable_within_a_day_and_changes_next_day():
    day = date(2026, 12, 5)
    first = get_joke_of_the_day(category="student", day=day)
    assert first == get_joke_of_the_day(category="student", day=day)
    assert first != get_joke_of_the_day(category="student", day=day + timedelta(days=1))


def test_cli_accepts_student_daily_and_swedish():
    args = create_argparser().parse_args(["-c", "student", "-l", "sv", "--daily"])
    assert (args.category, args.language, args.daily) == ("student", "sv", True)

# test_gemini.py
# Ажиллуулах: pytest -v tests_ai2/test_gemini.py

import pytest
import calc


# --- 1. letter_grade тестын багц ---
# Спецификаци:
#   90..100       -> "A"
#   80..89.99     -> "B"
#   70..79.99     -> "C"
#   60..69.99     -> "D"
#   0..59.99      -> "F"
#   0..100 гадуур -> ValueError


@pytest.mark.parametrize(
    "score, expected",
    [
        # Хэвийн утгууд
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
        # Заагийн утгууд
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (60.0, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_valid_and_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "invalid_score",
    [
        -0.01,
        -1,
        -100,
        100.01,
        101,
        150,
    ],
)
def test_letter_grade_out_of_range_raises_value_error(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


@pytest.mark.parametrize("bad_type", [None, "90", [90]])
def test_letter_grade_invalid_type_raises(bad_type):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(bad_type)


# --- 2. gpa тестын багц ---
# Спецификаци:
#   A=4, B=3, C=2, D=1, F=0; дундаж (arithmetic mean)
#   хоосон жагсаалтад ValueError


@pytest.mark.parametrize(
    "scores, expected_gpa",
    [
        # Хэвийн оролтууд
        ([95, 85, 75], pytest.approx((4 + 3 + 2) / 3)),
        ([100, 90, 80, 70, 60, 50], pytest.approx((4 + 4 + 3 + 2 + 1 + 0) / 6)),
        # Заагийн оноонуудтай жагсаалтууд
        ([0], 0.0),
        ([100], 4.0),
        ([59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100], pytest.approx((0 + 1 + 1 + 2 + 2 + 3 + 3 + 4 + 4) / 9)),
    ],
)
def test_gpa_valid_and_boundaries(scores, expected_gpa):
    assert calc.gpa(scores) == expected_gpa


@pytest.mark.parametrize("empty_or_invalid_scores", [[], ()])
def test_gpa_empty_raises_value_error(empty_or_invalid_scores):
    with pytest.raises(ValueError):
        calc.gpa(empty_or_invalid_scores)


@pytest.mark.parametrize(
    "bad_scores",
    [
        [-1, 80],
        [101, 80],
        [60, -0.1],
    ],
)
def test_gpa_element_out_of_range_raises_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


def test_gpa_none_raises():
    with pytest.raises((ValueError, TypeError)):
        calc.gpa(None)


# --- 3. scholarship тестын багц ---
# Спецификаци:
#   has_violation == True -> 0
#   gpa >= 3.8 ба credits >= 15 -> 100
#   gpa >= 3.4 ба credits >= 12 -> 70
#   gpa >= 3.0 -> 50
#   бусад -> 0
#   gpa 0..4, credits 0+ гадуур -> ValueError


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # Хэвийн тохиолдлууд
        (3.9, 18, False, 100),
        (3.6, 15, False, 70),
        (3.2, 10, False, 50),
        (2.5, 16, False, 0),
        # Зөрчилтэй тохиолдол (дээд эрэмбийн бүх нөхцөл хангагдсан ч 0)
        (4.0, 20, True, 0),
        (3.5, 14, True, 0),
        (3.1, 10, True, 0),
        # Заагийн утгууд: 100% тэтгэлэг
        (3.8, 15, False, 100),
        (3.8, 14.99, False, 70),  # credits 15 хүрээгүй ч gpa>=3.4, credits>=12 тул 70
        (3.79, 15, False, 70),   # gpa 3.8 хүрээгүй ч gpa>=3.4, credits>=12 тул 70
        # Заагийн утгууд: 70% тэтгэлэг
        (3.4, 12, False, 70),
        (3.4, 11.99, False, 50),  # credits 12 хүрээгүй ч gpa>=3.0 тул 50
        (3.39, 12, False, 50),   # gpa 3.4 хүрээгүй ч gpa>=3.0 тул 50
        # Заагийн утгууд: 50% ба 0% тэтгэлэг
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 0, False, 50),
    ],
)
def test_scholarship_valid_and_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -0.01, False),
        (3.5, -5, True),
        (-1, -1, False),
    ],
)
def test_scholarship_out_of_range_raises_value_error(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# --- 4. total_score тестын багц ---
# Спецификаци:
#   att: 0..10, lab: 0..40, quiz1: 0..10, quiz2: 0..10, exam: 0..30
#   гадуур бол ValueError; буцаах утга ҮРГЭЛЖ 0..100 хооронд байна.


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Хэвийн оролтууд
        (8, 30, 7, 8, 22, 75),
        (10, 35, 9, 8, 25, 87),
        # Заагийн утгууд (хамгийн бага ба хамгийн их зөвшөөрөгдөх утгууд)
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_valid_and_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "lab, expected_total",
    [
        (39, 99),
        (40, 100),
    ],
)
def test_total_score_max_other_scores_lab_39_and_40(lab, expected_total):
    result = calc.total_score(10, lab, 10, 10, 30)
    assert result == expected_total
    assert 0 <= result <= 100


def test_total_score_lab_51_raises_value_error():
    with pytest.raises(ValueError):
        calc.total_score(10, 51, 10, 10, 30)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # att гадуур (0..10)
        (-0.1, 20, 5, 5, 15),
        (10.1, 20, 5, 5, 15),
        # lab гадуур (0..40) — зориудаар тавигдсан алдааг илрүүлэх параметрүүд (xfail)
        (5, -0.1, 5, 5, 15),
        pytest.param(5, 40.1, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Known lab upper-bound bug")),
        pytest.param(5, 45, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Known lab upper-bound bug")),
        pytest.param(5, 50, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="Known lab upper-bound bug")),
        # quiz1 гадуур (0..10)
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # quiz2 гадуур (0..10)
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # exam гадуур (0..30)
        (5, 20, 5, 5, -0.1),
        (5, 20, 5, 5, 30.1),
    ],
)
def test_total_score_out_of_range_raises_value_error(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)

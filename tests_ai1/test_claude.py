"""calc.py-ийн pytest тестүүд (спецификацид үндэслэсэн).

Ажиллуулах: pytest -v tests_ai1/test_claude.py
"""
import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        # хэвийн утгууд
        (95, "A"), (85, "B"), (75, "C"), (65, "D"), (30, "F"),
        # заагийн утгууд (доод ба дээд захын хоёр тал)
        (100, "A"), (90, "A"), (89.99, "B"),
        (80, "B"), (79.99, "C"),
        (70, "C"), (69.99, "D"),
        (60, "D"), (59.99, "F"),
        (0, "F"), (0.01, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),                    # нэг дүн
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85, 75, 65, 10], 2.0),    # A,B,C,D,F -> (4+3+2+1+0)/5
        ([100, 90], 4.0),               # A-ийн заагууд
        ([89.99, 80], 3.0),             # B-ийн заагууд
        ([95, 85], 3.5),                # бутархай голч
        ([59.99, 0], 0.0),              # бүгд F
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, 101], [50, -5, 80]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "g, credits, violation, expected",
    [
        # хэвийн утгууд
        (3.9, 18, False, 100),
        (3.5, 13, False, 70),
        (3.2, 10, False, 50),
        (2.0, 20, False, 0),
        # заагууд: 100 мөнгөн дэвшил
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (3.79, 15, False, 70),   # gpa бага зэрэг дутуу
        (3.8, 14, False, 70),    # credits дутуу -> 70 түвшинд буурна
        # заагууд: 70
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        # заагууд: 50
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        # хамгийн бага / их утга
        (0, 0, False, 0),
        (4, 0, False, 50),
        # зөрчилтэй бол үргэлж 0
        (4.0, 30, True, 0),
        (3.5, 13, True, 0),
        (3.0, 10, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_valid(g, credits, violation, expected):
    assert scholarship(g, credits, violation) == expected


@pytest.mark.parametrize(
    "g, credits",
    [(-0.01, 10), (4.01, 10), (-1, 15), (5, 15), (3.5, -1), (3.5, -10)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(g, credits, violation):
    with pytest.raises(ValueError):
        scholarship(g, credits, violation)


# ----------------------------------------------------------------- total_score
def test_total_score_typical():
    assert total_score(8, 30, 7, 9, 25) == 79


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),   # зөвхөн ирц
        ((0, 40, 0, 0, 0), 40),   # зөвхөн лаб (спец: дээд хязгаар 40)
        ((0, 0, 10, 0, 0), 10),   # зөвхөн сорил 1
        ((0, 0, 0, 10, 0), 10),   # зөвхөн сорил 2
        ((0, 0, 0, 0, 30), 30),   # зөвхөн шалгалт
    ],
)
def test_total_score_single_component_max(args, expected):
    assert total_score(*args) == expected


# Мэдэгдэж буй алдаа: calc.py-д лабын дээд хязгаар 40 биш 50 гэж шалгагдаж байна.
_LAB_BUG = pytest.mark.xfail(strict=True, reason="Known lab upper-bound bug")


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15), (10.01, 20, 5, 5, 15), (11, 20, 5, 5, 15),   # ирц
        (5, -1, 5, 5, 15),                                              # лаб (доод)
        pytest.param((5, 40.01, 5, 5, 15), marks=_LAB_BUG),             # лаб (дээд)
        pytest.param((5, 41, 5, 5, 15), marks=_LAB_BUG),
        pytest.param((5, 50, 5, 5, 15), marks=_LAB_BUG),
        (5, 20, -1, 5, 15), (5, 20, 11, 5, 15),                         # сорил 1
        (5, 20, 5, -1, 15), (5, 20, 5, 11, 15),                         # сорил 2
        (5, 20, 5, 5, -1), (5, 20, 5, 5, 30.01), (5, 20, 5, 5, 31),     # шалгалт
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.parametrize(
    "args",
    [(10, 40, 10, 10, 30), (0, 0, 0, 0, 0), (5, 20, 5, 5, 15), (10, 0, 10, 0, 30)],
)
def test_total_score_always_between_0_and_100(args):
    """Инвариант: хүчинтэй оролтод үр дүн 0-100 хооронд."""
    assert 0 <= total_score(*args) <= 100


def test_total_score_lab_upper_boundary():
    """Бусад оноо дээд утгандаа байхад lab=39 -> 99, lab=40 -> 100."""
    assert total_score(10, 39, 10, 10, 30) == 99
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_lab_51_raises():
    """lab=51 спецификацийн хязгаараас (40) хол давсан тул ValueError гарна."""
    with pytest.raises(ValueError):
        total_score(10, 51, 10, 10, 30)

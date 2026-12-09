import pytest
from hypothesis import given, strategies as st

import calc


SCORES = st.lists(st.integers(0, 100), min_size=1, max_size=30)
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


# 1. Гаралтын олонлог: хүчинтэй оноо таван үнэлгээний аль нэгийг авна.
@given(score=st.floats(min_value=0, max_value=100))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Муж: хүчинтэй оноонуудаас бодсон голч 0–4 байна.
@given(scores=SCORES)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 3. Метаморф: оноонуудын дарааллыг эргүүлэхэд голч хэвээр байна.
@given(scores=SCORES)
def test_gpa_independent_of_order(scores):
    assert calc.gpa(scores) == calc.gpa(scores[::-1])


# 4. Инвариант: зөрчилтэй оюутны тэтгэлэг үргэлж 0 байна.
@given(gpa_tenths=st.integers(0, 40), credits=st.integers(0, 30))
def test_violation_gives_zero_scholarship(gpa_tenths, credits):
    assert calc.scholarship(gpa_tenths / 10, credits, True) == 0


# 5. Монотон чанар: ижил голчтой үед кредит нэмэгдэхэд тэтгэлэг буурахгүй.
@given(gpa_tenths=st.integers(0, 40), credits=st.integers(0, 30))
def test_more_credits_cannot_reduce_scholarship(gpa_tenths, credits):
    gpa = gpa_tenths / 10
    before = calc.scholarship(gpa, credits, False)
    after = calc.scholarship(gpa, credits + 1, False)
    assert after >= before


# 6. Инвариант: хүчинтэй задаргааны нийт оноо нь таван онооны нийлбэр.
@given(parts=st.fixed_dictionaries({
    name: st.integers(0, limit) for name, limit in LIMITS.items()
}))
def test_valid_total_equals_sum(parts):
    total = calc.total_score(**parts)
    assert total == sum(parts.values())
    assert 0 <= total <= 100


# 7. Алдааны гэрээ: нэг оноо ч хязгаараасаа гарвал ValueError өгнө.
@pytest.mark.parametrize("field", list(LIMITS))
@given(value=st.integers(min_value=-5, max_value=60))
def test_total_score_component_bounds(field, value):
    parts = dict.fromkeys(LIMITS, 0)
    parts[field] = value

    if 0 <= value <= LIMITS[field]:
        assert calc.total_score(**parts) == value
    else:
        with pytest.raises(ValueError):
            calc.total_score(**parts)
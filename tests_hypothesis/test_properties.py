import pytest
from hypothesis import example, given, strategies as st

import calc

# ---------- letter_grade ----------

# 1. Гаралтын олонлог
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Алдааны гэрээ: 0-100-аас гадуур бол ValueError
@given(score=st.one_of(
    st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100.001, allow_nan=False, allow_infinity=False),
))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Монотон: оноо өсөхөд дүн буурахгүй
@given(a=st.floats(0, 100, allow_nan=False), b=st.floats(0, 100, allow_nan=False))
def test_letter_grade_monotone(a, b):
    order = "FDCBA"
    lo, hi = min(a, b), max(a, b)
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


# ---------- gpa ----------

# 4. Муж / инвариант: 0 <= gpa <= 4
@given(scores=st.lists(st.floats(0, 100, allow_nan=False), min_size=1))
def test_gpa_in_0_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. Метаморф: дарааллаас үл хамаарна
@given(scores=st.lists(st.floats(0, 100, allow_nan=False), min_size=1))
def test_gpa_order_independent(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


# ---------- scholarship ----------

# 6. Инвариант: зөрчилтэй бол 0
@given(g=st.floats(0, 4, allow_nan=False), c=st.integers(0, 40))
def test_scholarship_violation_is_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# ---------- total_score ----------

# Спекийн мужууд: ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30
VALID = dict(att=st.floats(0, 10), lab=st.floats(0, 40), quiz1=st.floats(0, 10),
             quiz2=st.floats(0, 10), exam=st.floats(0, 30))
LIMITS = dict(att=10, lab=40, quiz1=10, quiz2=10, exam=30)


# 7. Муж: хүчинтэй оролтод үр дүн 0..100
@given(att=st.floats(0, 10), lab=st.floats(0, 40), q1=st.floats(0, 10),
       q2=st.floats(0, 10), exam=st.floats(0, 30))
def test_total_score_in_0_100(att, lab, q1, q2, exam):
    assert 0 <= calc.total_score(att, lab, q1, q2, exam) <= 100


# 8. Алдааны гэрээ: талбар бүр (lab-аас бусад) мужаас гадуур бол ValueError.
#    Нэг талбар мужаас гадуур (доод БА дээд тал), бусад нь мужид.
OTHER_FIELDS = ["att", "quiz1", "quiz2", "exam"]


@pytest.mark.parametrize("field", OTHER_FIELDS)
@given(data=st.data())
def test_total_score_invalid_field_raises(field, data):
    args = {k: data.draw(v) for k, v in VALID.items()}
    bad = data.draw(st.one_of(
        st.floats(max_value=-0.001, min_value=-1000, allow_nan=False),
        st.floats(min_value=LIMITS[field] + 0.001, max_value=1000, allow_nan=False)))
    args[field] = bad
    with pytest.raises(ValueError):
        calc.total_score(**args)


# 8b. Алдааны гэрээ: lab талбар. Hypothesis-ийн олсон сөрөг жишээг @example-ээр тогтоосон.
#     Код спекийг зөрчсөн тул xfail(strict=True): алдаа засагдвал (XPASS) тест улаан болно.
@pytest.mark.xfail(strict=True,
                   reason="calc.total_score: lab 40-өөс дээш (41..50) үед ValueError шидэхгүй, спек: лаб 0-40")
@given(att=st.floats(0, 10), quiz1=st.floats(0, 10), quiz2=st.floats(0, 10),
       exam=st.floats(0, 30),
       lab=st.one_of(st.floats(max_value=-0.001, min_value=-1000, allow_nan=False),
                     st.floats(min_value=40.001, max_value=1000, allow_nan=False)))
@example(att=0.0, quiz1=0.0, quiz2=0.0, exam=0.0, lab=41.0)
def test_total_score_lab_invalid_raises(att, quiz1, quiz2, exam, lab):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)	

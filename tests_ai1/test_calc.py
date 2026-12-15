"""Lab 13 - calc.py-iin spec (oracle) deer суурилсан тестүүд.

Тест нь кодыг бус СПЕЦИФИКАЦИЙГ шалгана. Spec-ээс зөрсөн тест унавал
тэр нь модульд суулгасан алдааг илрүүлсэн гэсэн үг.
"""
import math

import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize("score,expected", [
    (100, "A"), (90, "A"), (95.5, "A"),
    (89.99, "B"), (80, "B"),
    (79.99, "C"), (70, "C"),
    (69.99, "D"), (60, "D"),
    (59.99, "F"), (0, "F"), (0.0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("bad", [-0.01, -1, 100.01, 101, 1000, -1e9])
def test_letter_grade_out_of_range(bad):
    with pytest.raises(ValueError):
        letter_grade(bad)


# ------------------------------------------------------------------------- gpa
def test_gpa_single_each_grade():
    assert gpa([95]) == 4
    assert gpa([85]) == 3
    assert gpa([75]) == 2
    assert gpa([65]) == 1
    assert gpa([10]) == 0


def test_gpa_average():
    assert gpa([95, 85, 75, 65, 10]) == pytest.approx(2.0)
    assert gpa([100, 0]) == pytest.approx(2.0)
    assert gpa([90, 89.99]) == pytest.approx(3.5)


def test_gpa_boundary_scores():
    assert gpa([90, 80, 70, 60, 0]) == pytest.approx((4 + 3 + 2 + 1 + 0) / 5)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("bad", [[-1], [101], [90, 101], [-5, 80]])
def test_gpa_invalid_score_raises(bad):
    with pytest.raises(ValueError):
        gpa(bad)


def test_gpa_is_between_0_and_4():
    assert 0 <= gpa([0, 0, 0]) <= 4
    assert 0 <= gpa([100, 100, 100]) <= 4


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize("g,c,v,expected", [
    # 100% tier
    (3.8, 15, False, 100), (4.0, 15, False, 100), (4.0, 30, False, 100),
    # 100% tier-iin bagana: gpa esvel credits dutuu -> 70 tier
    (3.79, 15, False, 70), (3.8, 14, False, 70),
    # 70% tier
    (3.4, 12, False, 70), (3.8, 12, False, 70), (3.79, 12, False, 70),
    # 70% tier dutuu -> 50
    (3.39, 12, False, 50), (3.4, 11, False, 50), (3.8, 11, False, 50),
    # 50% tier
    (3.0, 0, False, 50), (3.0, 20, False, 50), (3.39, 30, False, 50),
    # 0
    (2.99, 20, False, 0), (0, 0, False, 0), (0.0, 100, False, 0),
])
def test_scholarship_tiers(g, c, v, expected):
    assert scholarship(g, c, v) == expected


@pytest.mark.parametrize("g,c", [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0)])
def test_scholarship_violation_is_always_zero(g, c):
    assert scholarship(g, c, True) == 0


@pytest.mark.parametrize("g,c", [(-0.01, 12), (4.01, 12), (5, 12), (3.5, -1), (-1, -1)])
@pytest.mark.parametrize("v", [False, True])
def test_scholarship_invalid_input(g, c, v):
    # Validation zөrchlөөс umnu ajillana (violation=True ch ValueError).
    with pytest.raises(ValueError):
        scholarship(g, c, v)


def test_scholarship_bounds_are_inclusive():
    assert scholarship(0, 0, False) == 0
    assert scholarship(4, 0, False) == 50
    assert scholarship(4, 15, False) == 100


# ----------------------------------------------------------------- total_score
def test_total_score_typical():
    assert total_score(8, 35, 7, 9, 25) == 84


def test_total_score_all_zero_and_all_max():
    assert total_score(0, 0, 0, 0, 0) == 0
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize("args", [
    (10, 0, 0, 0, 0), (0, 40, 0, 0, 0), (0, 0, 10, 0, 0),
    (0, 0, 0, 10, 0), (0, 0, 0, 0, 30),
])
def test_total_score_each_component_at_its_max(args):
    assert total_score(*args) == sum(args)


@pytest.mark.parametrize("args", [
    (-0.01, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),    # irts
    (0, -0.01, 0, 0, 0),                          # lab dood
    (0, 0, -0.01, 0, 0), (0, 0, 10.01, 0, 0),    # quiz1
    (0, 0, 0, -0.01, 0), (0, 0, 0, 10.01, 0),    # quiz2
    (0, 0, 0, 0, -0.01), (0, 0, 0, 0, 30.01),    # shalgalt
])
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        total_score(*args)


# КОД алдаатай: calc.total_score `lab > 50` гэж шалгадаг, спек нь лаб 0-40.
_LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.total_score: lab 40-өөс дээш (..50) үед ValueError шидэхгүй, спек: лаб 0-40",
)


@pytest.mark.parametrize(
    "lab",
    [pytest.param(v, marks=_LAB_BUG) for v in (40.01, 41, 45, 50)],
)
def test_total_score_lab_above_40_raises(lab):
    # SPEC: lab 0-40. Lab=41..50 uyd ValueError garch, 100-aas ihgui baih ystoi.
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


@_LAB_BUG
def test_total_score_never_exceeds_100():
    # Spec: butsaah utga URGELJ 0-100.
    for lab in (0, 20, 40, 40.0):
        r = total_score(10, lab, 10, 10, 30)
        assert 0 <= r <= 100
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)  # 110 butsaah ёsgүi


# ------------------------------------------------------------- cross-function
def test_pipeline_total_to_letter_to_scholarship():
    s = total_score(10, 40, 10, 10, 30)
    assert letter_grade(s) == "A"
    g = gpa([s, 92, 95])
    assert g == 4
    assert scholarship(g, 15, False) == 100


def test_letter_grade_accepts_total_score_range():
    for att in (0, 10):
        for lab in (0, 40):
            assert letter_grade(total_score(att, lab, 0, 0, 0)) in "ABCDF"

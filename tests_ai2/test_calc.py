import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------------------
# letter_grade tests
# Спецификаци:
#   90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
#   60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("score", "expected"),
    [
        # F зааг утгууд (0 - 59.99)
        (0, "F"),
        (0.01, "F"),
        (25, "F"),
        (59.99, "F"),
        # D зааг утгууд (60 - 69.99)
        (60, "D"),
        (60.01, "D"),
        (65, "D"),
        (69.99, "D"),
        # C зааг утгууд (70 - 79.99)
        (70, "C"),
        (70.01, "C"),
        (75, "C"),
        (79.99, "C"),
        # B зааг утгууд (80 - 89.99)
        (80, "B"),
        (80.01, "B"),
        (85, "B"),
        (89.99, "B"),
        # A зааг утгууд (90 - 100)
        (90, "A"),
        (90.01, "A"),
        (95, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries_and_equivalence(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-100, -1, -0.01, 100.01, 101, 200])
def test_letter_grade_out_of_range_raises(invalid_score):
    with pytest.raises(ValueError):
        letter_grade(invalid_score)


# ---------------------------------------------------------------------------
# gpa tests
# Спецификаци:
#   дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
#   хоосон жагсаалтад ValueError.
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),  # (4 + 3 + 2 + 1 + 0) / 5 = 2.0
        ([90, 80, 90], pytest.approx(3.6666666666666665)),
        ([60, 70, 80, 90, 100], pytest.approx(2.8)),  # D,C,B,A,A = (1+2+3+4+4)/5; AI anh 3.0 gej buruu toocson, zassan
    ],
)
def test_gpa_valid_scores(scores, expected_gpa):
    assert gpa(scores) == expected_gpa


@pytest.mark.parametrize(
    "invalid_scores",
    [
        [],
        [-1],
        [90, 105],
        [80, -0.5],
    ],
)
def test_gpa_empty_or_invalid_score_raises(invalid_scores):
    with pytest.raises(ValueError):
        gpa(invalid_scores)


# ---------------------------------------------------------------------------
# scholarship tests
# Спецификаци:
#   зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
#   gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
#   gpa 0-4, credits 0+ гадуур бол ValueError.
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Зөрчилтэй тохиолдол бүх нөхцөлийг дарна
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.5, 14, True, 0),
        (3.2, 10, True, 0),
        # 100% тэтгэлэг: gpa >= 3.8 ба credits >= 15
        (3.8, 15, False, 100),
        (4.0, 18, False, 100),
        # 3.8 хүрэх ч credits 15-аас бага -> 3.4 ба 12-ийн дүрэмд орж 70%
        (3.8, 14, False, 70),
        # 70% тэтгэлэг: gpa >= 3.4 ба credits >= 12
        (3.4, 12, False, 70),
        (3.79, 12, False, 70),
        # 3.4 хүрэх ч credits 12-оос бага -> 3.0-ийн дүрэмд орж 50%
        (3.4, 11, False, 50),
        # 50% тэтгэлэг: gpa >= 3.0 (credits 12-оос бага эсвэл 3.4-өөс доош)
        (3.0, 0, False, 50),
        (3.0, 12, False, 50),
        (3.39, 15, False, 50),
        # 0% тэтгэлэг: gpa < 3.0
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_rules_and_boundaries(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (-1.0, 10, True),
        (4.5, 12, False),
        (3.5, -1, False),
        (3.5, -0.1, True),
    ],
)
def test_scholarship_invalid_inputs_raise(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score tests
# Спецификаци:
#   Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
#   сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
#   Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.
# ---------------------------------------------------------------------------
# KOD aldaatai: calc.total_score `lab > 50` gej shalgadag, spec n lab 0-40.
_LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.total_score: lab 40-өөс дээш (..50) үед ValueError шидэхгүй, спек: лаб 0-40",
)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected_total"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (8, 32, 7, 9, 24, 80),
    ],
)
def test_total_score_valid_boundaries(att, lab, quiz1, quiz2, exam, expected_total):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected_total
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # ирц (0-10) гадуур
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        # лаб (0-40) гадуур (41..50 нь кодын алдаагаар өнгөрөх ёстой тул ValueError хүлээнэ)
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=_LAB_BUG),
        pytest.param(5, 50, 5, 5, 15, marks=_LAB_BUG),
        # сорил 1 (0-10) гадуур
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # сорил 2 (0-10) гадуур
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # шалгалт (0-30) гадуур
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)

#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=66.53)
    assert var_0 == "D"


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"A\x10\x0e\xc6m\x06\xea\xd4")


def test_2():
    var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)
    assert var_32 == 0


def test_3():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    var_55 = calc_.total_score(
        att=var_32, lab=var_32, quiz1=var_32, quiz2=var_32, exam=var_32
    )
    assert var_55 == 0
    var_57 = calc_.letter_grade(score=var_32)
    assert var_57 == "F"


def test_4():
    var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)
    assert var_32 == 0
    var_41 = calc_.total_score(
        att=var_32, lab=var_32, quiz1=var_32, quiz2=var_32, exam=var_32
    )
    assert var_41 == 0


def test_5():
    var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)
    assert var_32 == 0
    var_41 = calc_.total_score(
        att=var_32, lab=var_32, quiz1=var_32, quiz2=var_32, exam=var_32
    )
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_32)


def test_6():
    var_32 = hash
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=1500.2, quiz1=var_32, quiz2=3.8, exam=[217.54])


def test_7():
    var_1 = float
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1348, credits=var_1, has_violation=[-4705, 0])


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[77.53, -2209.55, True])


def test_9():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    var_59 = calc_.scholarship(gpa_val=3.8, credits=592, has_violation=var_32)
    assert var_59 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_59,
            lab=var_32,
            quiz1=(False, False, False),
            quiz2=var_32,
            exam=b"=\xc0\x16\x15\xfa\xbc\x19\x98\x9f1",
        )


@pytest.mark.xfail(strict=True)
def test_10():
    var_43 = calc_.gpa(scores=[True])
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores=complex(477.29347, -1331.5268783))


def test_11():
    var_41 = float
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1014, credits=var_41, has_violation=var_41)


def test_12():
    var_29 = list
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1288.68, lab=var_29, quiz1=(1,), quiz2=-1987.58, exam=var_29
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True, credits=-1288.68, has_violation=(False, 1213, -26.32)
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"S9#\xe3(\x96\\\x84\x9f")


def test_15():
    var_28 = calc_.scholarship
    var_29 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_28)
    assert var_29 == 0


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"]\xc0m\x06\xe5\x9c")


def test_17():
    var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)
    assert var_32 == 0
    var_44 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_32, lab=-3064, quiz1=var_32, quiz2=var_44, exam=var_32
        )


def test_18():
    var_32 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_32, lab=var_32, quiz1=822, quiz2=-980.38, exam=var_32)


def test_19():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_32,
            lab=var_32,
            quiz1=var_32,
            quiz2=295.28,
            exam="Ly srO3@e0p%\x0b(P",
        )


def test_20():
    var_32 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_32, lab=var_32, quiz1=-2080.75, quiz2=var_32, exam=3.8
        )


def test_21():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_32, lab=var_32, quiz1=var_32, quiz2=-2102.19, exam=var_32
        )


def test_22():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_32, lab=var_32, quiz1=var_32, quiz2=var_32, exam=396)


def test_23():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    var_59 = calc_.scholarship(gpa_val=3.8, credits=592, has_violation=var_32)
    assert var_59 == 100


def test_24():
    var_32 = calc_.scholarship(gpa_val=True, credits=1872, has_violation=None)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_32, lab=0, quiz1=var_32, quiz2=var_32, exam=-763)


def test_25():
    var_32 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=None)
    assert var_32 == 50

#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_15 = calc_.letter_grade(score=False)
    assert var_15 == "F"


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(-528.99, "Буруу оролт", -1547.41))


def test_2():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    var_38 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1,
            credits={
                "Шалгалт 0-30 хооронд": -1,
                "B": True,
                "Шалгалт 0-30 хооронд": True,
            },
            has_violation=var_38,
        )


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"j\xb6\x11c`\x17\xa9\x92'm\x9e4\x83")


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_5():
    var_16 = calc_.scholarship(
        gpa_val=False, credits=True, has_violation=b"\xc6XY5\xbe\xdb<\xbd\xa7B"
    )
    assert var_16 == 0
    var_26 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=var_16, quiz2=var_16, exam=var_16
    )
    assert var_26 == 0


def test_6():
    var_16 = calc_.scholarship(gpa_val=3.4, credits=2395, has_violation=set())
    assert var_16 == 70
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=False, quiz1=var_16, quiz2=var_16, exam=var_16
        )


def test_7():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0


def test_8():
    var_16 = calc_.scholarship(gpa_val=3.4, credits=2395, has_violation=set())
    assert var_16 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_16, credits=[], has_violation=var_16)


@pytest.mark.xfail(strict=True)
def test_9():
    var_17 = calc_.gpa(scores=(False,))
    assert var_17 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.scholarship
    calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=-852, exam=["*.(qY\r:X?"]
    )


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"6<\xbaK\x00\xb9")


def test_11():
    var_1 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1408,
            lab=var_1,
            quiz1=var_1,
            quiz2=var_1,
            exam=lambda *args, **kwargs: [],
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"RXD\r8M9\xc9\xd2\xc6 \x84\xb4Z^\xf2\xce")


def test_13():
    var_16 = calc_.scholarship(gpa_val=3.4, credits=2395, has_violation=set())
    assert var_16 == 70
    var_46 = calc_.letter_grade(score=var_16)
    assert var_46 == "C"


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`?\xe4\x1cCW\xcc\r\xd1\xcc0\xc1\x8d\x04\xd6")


def test_15():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_16, quiz1=var_16, quiz2=324.69, exam=var_16
        )


def test_16():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-4328.14, has_violation=-1547.41)


def test_17():
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=-470.12, quiz1=True, quiz2=[], exam=None)


def test_18():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=732.27, quiz1=var_16, quiz2=var_16, exam=calc_.gpa
        )


def test_19():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16,
            lab=var_16,
            quiz1=-2215.55,
            quiz2=complex(-3180.60567, 1374.0),
            exam=set(),
        )


def test_20():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_16, lab=var_16, quiz1=1525, quiz2=var_16, exam=var_16)


def test_21():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_16, lab=var_16, quiz1=0, quiz2=var_16, exam=1556)


def test_22():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_16, quiz1=var_16, quiz2=var_16, exam=-2622.53
        )


def test_23():
    var_16 = calc_.scholarship(gpa_val=3.4, credits=2395, has_violation=set())
    assert var_16 == 70


def test_24():
    var_16 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=var_16, quiz1=var_16, quiz2=-314.66, exam=var_16
        )


def test_25():
    var_16 = calc_.scholarship(gpa_val=3.8, credits=False, has_violation={})
    assert var_16 == 50


import re

P = "tests_ai2/test_calc.py"
s = open(P, encoding="utf-8").read()


def sub_once(pattern, repl):
    global s
    s, n = re.subn(pattern, repl, s, flags=re.M)
    assert n == 1, f"1 udaa taarah yostoi, {n} taarsan: {pattern}"


# 1) gpa: AI-iin toо buruu (D,C,B,A,A = (1+2+3+4+4)/5 = 2.8)
sub_once(r"\(\[60, 70, 80, 90, 100\], 3\.0\),",
         "([60, 70, 80, 90, 100], pytest.approx(2.8)),  # D,C,B,A,A = (1+2+3+4+4)/5; AI anh 3.0 gej buruu toocson, zassan")

# 2) lab: KOD spec-iig zuruusen -> xfail(strict=True)
sub_once(r"^(\s*)\(5, 41, 5, 5, 15\),", r"\1pytest.param(5, 41, 5, 5, 15, marks=_LAB_BUG),")
sub_once(r"^(\s*)\(5, 50, 5, 5, 15\),", r"\1pytest.param(5, 50, 5, 5, 15, marks=_LAB_BUG),")

bug = '''# KOD aldaatai: calc.total_score `lab > 50` gej shalgadag, spec n lab 0-40.
_LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.total_score: lab 40-өөс дээш (..50) үед ValueError шидэхгүй, спек: лаб 0-40",
)


'''
m = re.search(r"^@pytest\.mark\.parametrize\(\s*\(\"att\", \"lab\"", s, re.M)
assert m, "total_score-iin parametrize olдсонгүй"
s = s[:m.start()] + bug + s[m.start():]

open(P, "w", encoding="utf-8").write(s)
print("OK")

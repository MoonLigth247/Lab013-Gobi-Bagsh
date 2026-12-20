# Лаб 13: Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

Овог нэр: Н.Мөнхбаяр

Оюутны код: B242270058

## Орчин (анхны туршилт, 2026-12-15)

(venv) debain13@debian:~/Lab013-Gobi-Bagsh/starter/starter$ python3 --version

Python 3.13.5

(venv) debain13@debian:~/Lab013-Gobi-Bagsh/starter/starter$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"

hypothesis==6.170.36

mutmut==3.10.0

pynguin==0.48.0

pytest==8.4.2

pytest-cov==7.1.0

### Дахин шалгасан орчин (2026-12-20)

Репогийн эх файлуудыг цэвэр ажлын хавтсанд GitHub-аас авч, шинэ virtual environment-д `pip install -r requirements.txt` ажиллуулж дахин шалгасан. Энэ шалгалтыг AI туслах гүйцэтгэсэн; анхны туршилтын гаралтыг өөрчилж зохиогоогүй. Орчны гаралт: `results/recheck-environment.txt`.

```text
Python 3.12.16
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

`calc.py` нь Starter commit (`817c0009`)-ийнхтай ижил. Зориуд оруулсан алдааг засалгүй үлдээсэн.

## Хэсэг A: Pynguin (хайлтад суурилсан үүсгэлт)

Анхны үүсгэлтийн тушаал:

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin -v --project-path . --module-name calc \
        --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
```

Pynguin-ийн санамсаргүй хайлтаас шалтгаалан өмнөх хэмжилт (25 тест, line 94.9%, branch 93.3%) болон репод хамгийн сүүлд хадгалсан үүсгэгдсэн багц (26 тест) зөрж байсан. 2026-12-20-нд **үүссэн тестийн одоогийн файлыг өөрчлөлгүйгээр** дахин хэмжиж, доорх одоогийн үр дүнг авсан. Өмнөх хэмжилт `71895dcc` commit-ийн results/ дотор хадгалагдсан, үүсгэлтийн түүхэн лог `results/pynguin-run.txt` хэвээр байна.

```bash
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

| Үзүүлэлт | Утга | Нотолгоо |
|---|---|---|
| Тестийн тоо | 26 (25 passed, 1 xfailed) | results/pytest-pynguin.txt |
| Line хамралт | 38/39 = 97.4% | results/cov-pynguin.json |
| Branch хамралт | 29/30 = 96.7% | results/cov-pynguin.json |
| Хамрагдаагүй мөр | 51 (`return 100`) | results/pytest-pynguin.txt |

51-р мөр нь `scholarship` функцийн GPA >= 3.8, credits >= 15 нөхцөлийг зэрэг хангах салаа юм. Жишээ нь `test_25` GPA=3.8 боловч credits=False тул 50%-ийн тэтгэлэг авдаг, 100%-ийн салааг ажиллуулаагүй.

### Үүссэн тестийн ажиглалт

1. **`test_13`**: `scholarship(gpa_val=3.4, credits=2395, has_violation=set())` нь 70, дараа нь `letter_grade(70)` нь C гэсэн assertion-тэй. Одоогийн кодын гаралтыг хадгалсан regression тест бөгөөд 2395 кредит, set төрлийн оролт домайны бодит жишээ биш. Хүний тест бол 3.4, 12 кредит, False гэсэн заагийн утгыг зориуд сонгоно.
2. **`test_5`**: тэтгэлгийн 0 гаралтыг `total_score`-ийн таван талбарт дамжуулж 0 гэж баталжээ. Эдгээр функцийн оролтуудын хооронд бизнесийн утга бүхий холбоо шаардлагаар байхгүй. Хүний бичсэн тест нь тус бүрийн зөвшөөрөгдөх дээд, доод заагийг зориуд шалгана.
3. **`test_18`**: `lab=732.27` үед ValueError хүлээдэг. Энэ нь лабораторийн буруу дээд хязгаар 50 байсан ч ногоон гардаг; харин алдааг илрүүлэх 40.01, 41, 50 зэрэг заагийн утгыг энэ тест шалгахгүй.

### `xfail(strict=True)` тохиолдол

Одоогийн үүссэн багцын `test_9`:

```python
@pytest.mark.xfail(strict=True)
def test_9():
    var_17 = calc_.gpa(scores=(False,))
    assert var_17 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.scholarship
    calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=-852, exam=["*.(qY\r:X?"]
    )
```

`scholarship` функцийг тоон онооны оронд дамжуулснаар `total_score`-ийн 60-р мөрөнд `TypeError` гарна. Үүнийг `pytest tests_pynguin/test_calc.py::test_9 --runxfail` ажиллуулж баталгаажуулсан (`results/pynguin-xfail-explanation.txt`); энэ тусгай ажиллуулалтын уналт зориуд хүлээгдэж байгаа. Спект заасан тоон оролтын хүрээнээс гадуурх төрөл тул энэ нь нуугдсан алдааг олсон хэрэг биш. `strict=True` нь гэнэтийн XPASS-ийг алдаа гэж үздэг.

### Pynguin нуугдсан алдааг олсон уу?

Үгүй. Pynguin кодын тухайн үеийн гаралтыг regression assertion болгох бөгөөд спецификацийг oracle болгон ашиглаагүй. 97.4% line, 96.7% branch гэдэг нь бараг бүх мөр, салаа ажилласныг л харуулна; `lab`-ийн буруу хязгаар 40-өөс их, 50 хүртэлх утгыг өнгөрүүлж байгааг энэ багц илрүүлээгүй. Өндөр хамралт нь алдаагүйн баталгаа биш.

## Хэсэг B: Hypothesis (шинж чанарт суурилсан тест)

Файл: `tests_hypothesis/test_properties.py`. 12 тест (8 шинж чанар, нэг нь `parametrize`-аар 4 талбарт, `lab` тусдаа тест).

| # | Шинж чанар | Төрөл |
|---|---|---|
| 1 | `letter_grade` буцаах утга {A,B,C,D,F}-д | гаралтын олонлог |
| 2 | `letter_grade` 0-100-аас гадуур бол ValueError | алдааны гэрээ |
| 3 | `letter_grade` оноо өсөхөд дүн буурахгүй | монотон |
| 4 | `gpa` 0 ≤ gpa ≤ 4 | муж / инвариант |
| 5 | `gpa` жагсаалтын дарааллаас үл хамаарна | метаморф |
| 6 | `scholarship` зөрчилтэй бол 0 | инвариант |
| 7 | `total_score` хүчинтэй оролтод 0..100 | муж / инвариант |
| 8 | `total_score` талбар бүр мужаас гадуур бол ValueError | алдааны гэрээ (талбар бүрт) |

Шинж чанар 8-д нэг талбарыг спекийн мужаас гадуур (доод ба дээд талд, -1000..1000), бусад дөрвийг
мужид нь (ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30) үүсгэсэн.

### Улаан гаралт (results/hypothesis-bug.txt)

`pytest tests_hypothesis` үр дүн: 1 failed, 11 passed.

    FAILED test_total_score_invalid_field_raises[lab] - Failed: DID NOT RAISE <class 'ValueError'>
    Failing test case: field='lab', Draw 1-5: 0.0, Draw 6: 41.0

Hypothesis хамгийн жижиг сөрөг жишээг хумьсан: бусад талбар `0.0`, `lab=41.0`.

### Алдааг спектэй харьцуулах

Спек: «лаб 0-40; гадуур бол ValueError». `lab=41.0` нь мужаас гадуур тул ValueError шидэх ёстой.
Гэтэл `total_score(0, 41.0, 0, 0, 0)` ValueError шидэлгүй 41.0 буцаалаа. `calc.py` дотор
шалгалт `lab > 50` гэж бичигдсэн (мессеж нь «Лаб 0-40» гэх ч), өөрөөр хэлбэл дээд заагийг
спекээс (40) өндөр тавьсан тул 40-өөс их, 50 хүртэл хоорондох лаб оноо шалгалтыг давдаг.
Нэг шинж чанар («буцаах утга 0-100») өргөн мужтай үед энэ алдааг олохгүй байсан тул
талбар бүрийн алдааны гэрээг тусад нь шалгах нь шийдвэрлэх ач холбогдолтой болсон.

### Сөрөг жишээг тогтоосон нь (@example + xfail)

`.hypothesis/` хавтас gitignore-д байдаг тул багшийн clone дээр санамсаргүй үүсгэлт алдааг дахин
олохгүй байж болно. Иймд `lab` талбарын шалгалтыг тусдаа тест болгож, олдсон жишээг `@example`-ээр
тогтоож, `@pytest.mark.xfail(strict=True)` тавьсан. `calc.py` өөрчлөгдөөгүй. Алдаа засагдвал (XPASS)
`strict=True` тестийг улаан болгоно.

Хамралт (results/pytest-hypothesis.txt, results/cov-hypothesis.json):
**Line 29/39 = 74.4%, Branch 20/30 = 66.7%** (11 passed, 1 xfailed).
Хамрагдаагүй мөр: 41, 47, 50-56, 63. 2026-12-20-ны шинэ орчинд мөн адил үр дүн гарсан (`results/pytest-hypothesis-recheck.txt`, `results/cov-hypothesis-recheck.json`).

## Хэсэг C: LLM (хоёр AI-ийн уралдаан)

| | AI 1 | AI 2 |
|---|---|---|
| AI | Claude (Anthropic) | Gemini (Google) |
| Загвар | Claude Sonnet 5.5 (анхны бүртгэлд бичсэнээр) | Gemini (Google-ийн үнэгүй хувилбар; ашигласан нарийн загварын нэрийг тэмдэглээгүй) |
| Огноо | 2026-12-15 | 2026-12-15 |
| Prompt | [prompts/ai1.md](prompts/ai1.md) | [prompts/ai2.md](prompts/ai2.md) |
| Багц | tests_ai1/ | tests_ai2/ |

Хоёр AI-д `calc.py`-г спецификацитай нь хавсарган ижил эхний prompt өгсөн (эхний prompt-ын бичвэрийг хэрэглэгч 2026-12-20-нд баталгаажуулсан). Давталтын prompt-ын бичвэрийг мөн оюутан 2026-12-20-нд баталгаажуулсан бөгөөд хоёр prompt файлын 2-р удаагийн хэсэгт хадгалсан.

### Давталтын өмнөх хэмжилт

| | Тест | Хадгалсан pytest үр дүн | Line % | Branch % | Нотолгоо |
|---|---:|---|---:|---:|---|
| AI 1 | 57 | 53 passed, 4 xfailed | 100.0 | 100.0 | pytest-ai1-before.txt, cov-ai1-before.json |
| AI 2 | 75 | 72 passed, 3 failed | 100.0 | 100.0 | pytest-ai2-before.txt, cov-ai2-before.json |

AI 1-ийн өмнөх хэмжилтийн үед 4 алдааг барьсан кейсийг аль хэдийн xfail болгосон байсан; AI 2-ын хэмжилт засвар хийхээс өмнөх. Дээрх ба доорх бүх үр дүнгийн файлууд `results/` дотор бий.

### Засварын бүртгэл

| Тест | Алдааны мөр/гаралт | Аль нь буруу | Хийсэн засвар |
|---|---|---|---|
| AI 1: `test_total_score_lab_above_40_raises[40.01, 41, 45, 50]` (өмнө ба дараа) | DID NOT RAISE ValueError; calc.py:62 | КОД — лаб 0–40 байх ёстой | 4 кейсийг xfail(strict=True)-ээр хадгалсан |
| AI 1: `test_total_score_never_exceeds_100` (давталт) | DID NOT RAISE ValueError; `total_score(10,50,10,10,30)` нь 110 | КОД — нийт 0–100 нөхцөлийг зөрчсөн | xfail(strict=True) |
| AI 2: `test_gpa_valid_scores[scores4-3.0]` (өмнө) | assert 2.8 == 3.0, test_calc.py:69 | AI — D,C,B,A,A = (1+2+3+4+4)/5 = 2.8 | Хүлээлтийг 2.8 болгосон |
| AI 2: `test_total_score_out_of_range_raises[5-41-5-5-15]`, `[5-50-5-5-15]` (өмнө) | DID NOT RAISE ValueError; calc.py:62 | КОД — лабын дээд зааг буруу | Хоёуланг нь xfail(strict=True)-ээр хадгалсан; 50 кейсийг 2026-12-20-нд буцаан нэмсэн |
| AI 2: `test_gpa_valid_and_repeating_decimals[scores3-3.0]` (давталт) | assert 2.8 == 3.0, test_calc.py:73 | AI — ижил тооцооллын алдаа | 2.8 болгож зассан |
| AI 2: `test_total_score_out_of_range_and_multi_invalid_raises[5-41-5-5-15]` (давталт) | DID NOT RAISE ValueError; calc.py:62 | КОД | xfail(strict=True) |

### Давталт (Лекц 13-ын мөчлөг)

Анхны хэмжилтэд хоёр AI-ийн line болон branch coverage 100%, Missing багана хоосон байсан. Иймээс нэмэлт хамрах мөр өгөх боломжгүй тул давталтаар олон оронтой бутархай GPA, давхар хүчингүй талбар, нийт оноо 0–100 байх нөхцөл зэрэг нэмэлт edge case шалгахыг хүссэн.

Хоёр дахь prompt (оюутны баталгаажуулсан эх бичвэр):

> Hamralt Line 100%, Branch 100% bolson, Missing baganad mur alga. Spec-iin daraah edge case-uudiig nemj, ulduulj baigaa test-uudiig bich

| | Тест (өмнө → дараа) | Line % (өмнө → дараа) | Branch % (өмнө → дараа) | Давталтын хадгалсан гаралт |
|---|---|---|---|---|
| AI 1 | 57 → 83 | 100.0 → 100.0 | 100.0 → 100.0 | 78 passed, 5 failed |
| AI 2 | 75 → 81 | 100.0 → 100.0 | 100.0 → 100.0 | 79 passed, 2 failed |

Нотолгоо: `results/pytest-ai1-after.txt`, `results/pytest-ai2-after.txt` болон дөрвөн coverage JSON (`cov-ai1-before.json`, `cov-ai1-after.json`, `cov-ai2-before.json`, `cov-ai2-after.json`). `after` гэдэг нь давталтын дараах, унасан тестүүдийг ангилж засахаас өмнөх хэмжилт юм. Давталтын анхны логийг хэвээр хадгалсан.

```bash
python covpct.py results/cov-ai1-before.json
python covpct.py results/cov-ai1-after.json
python covpct.py results/cov-ai2-before.json
python covpct.py results/cov-ai2-after.json
```

2026-12-20-ны дахин шалгалтаар AI 2-ын багц дахь анхны `lab=50` алдааг барьдаг кейсийг буцаан нэмсэн. Эцсийн үр дүн: AI 1 — **78 passed, 5 xfailed** (`results/pytest-ai1-recheck.txt`); AI 2 — **80 passed, 2 xfailed** (`results/pytest-ai2-final.txt`, `results/cov-ai2-final.json`). Хоёуланд line 100%, branch 100%.

### Аль нэг AI нуугдсан алдааг олсон уу?

Хоёулаа олсон. Спецификаци (лаб 0–40) өгснөөр кодын одоогийн зан төлвийг хуулалгүй, буруу оролтод ValueError хүлээх тест бичиж чадсан. AI 1 мөн 110 оноо буцаах боломжийг илрүүлсэн боловч энэ нь лабын хязгаарын нэг алдааны үр дагавар юм. AI 2 GPA-ийн хүлээлтийг 3.0 гэж буруу тооцоолсон нь AI-ийн тестийг спецификацитай өөрөө тулгаж шалгах шаардлагатайг харуулсан.

## Харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | 74.4 | 66.7 | Тийм |
| AI 1 (Claude) | 100.0 | 100.0 | Тийм |
| AI 2 (Gemini) | 100.0 | 100.0 | Тийм |

Pynguin-ийн JSON нь одоогийн үүссэн багцын хэмжилт; Hypothesis-ийнх `cov-hypothesis.json`; AI-ийнх `cov-ai1-after.json` ба `cov-ai2-after.json`-ээс авсан. Эцсийн засварын дараах JSON-ууд мөн AI-ийн 100% / 100%-ийг баталсан.

## Дүгнэлт

Pynguin нь спецификацигүйгээр regression тест, өндөр хамралт хурдан өгч чадсан боловч нуугдсан алдааг олоогүй. Түүний 97.4% line ба 96.7% branch хамралт нь кодын ажилласан хэсгийг харуулсан ч зөв үр дүнг батлаагүй. Hypothesis бага хамралттай (74.4%, 66.7%) боловч талбар бүрийн алдааны гэрээг шалгаснаар `lab=41.0` гэсэн сөрөг жишээг олж хумьсан. Хоёр AI спецификацийг oracle болгон ашиглаж, 100% line ба branch хамралттайгаар нуугдсан алдааг илрүүлсэн. AI 2-ын хүлээлтийн алдаа нь автоматаар үүссэн тестийг өөрөө нягтлах хэрэгтэйг харуулсан. Лекц 9, 11-ийн хамралтын ойлголттой холбовол, ажилласан мөрийн тоо өндөр байх нь алдаа илрүүлэлт өндөр гэсэн үг биш. Pynguin-ийг legacy кодонд regression тестийн эхний багц үүсгэхэд хэрэглэж болно. Hypothesis-ийг тодорхой инвариант, алдааны гэрээтэй тооцоолол болон validator-д хэрэглэхэд тохиромжтой. LLM-ийг спецификацитай төсөлд edge case-ийн санаа гаргахад ашиглаж, гурван аргыг хослуулан тестийн чанарыг сайжруулах нь зүйтэй.

## Эцсийн шалгалт

Шинэ Python 3.12.16 virtual environment-д репогийн тестүүдийг авч, шаардлагатай багцуудыг суулгаад бүх багцыг ажиллуулсан. Репогоо clone хийсний дараа доорх командуудаар дахин шалгаж болно.

```bash
python -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
git diff 817c0009 HEAD -- calc.py
```

| Багц | Passed | Xfailed |
|---|---:|---:|
| Pynguin | 25 | 1 |
| Hypothesis | 11 | 1 |
| AI 1 | 78 | 5 |
| AI 2 | 80 | 2 |
| Нийт | 194 | 9 |

Нотолгоо: `results/pytest-all-recheck.txt`. GitHub дахь Starter болон засварын өмнөх HEAD-ийн calc.py blob SHA (`2d9de7b429a129229b51456eb8cda538f4e3cc76`) ижил бөгөөд энэ засвараар өөрчлөгдөөгүй.

Git түүхийн тэмдэглэл: анхны улаан Hypothesis гаралт болон тогтоосон тест нэг `63bac2cb` (B2) commit-д орсон; тусдаа B1 commit хийгдээгүй тул өнгөрсөн түүхийг нөхөж хуурамчаар өөрчлөөгүй.

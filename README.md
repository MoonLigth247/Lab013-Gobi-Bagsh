# Лаб 13: Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

Овог нэр:
Оюутны код:

## Орчин

## Хэсэг A: Pynguin (хайлтад суурилсан үүсгэлт)

Ажиллуулсан тушаалууд (гаралт бүр `results/` хавтсанд хадгалагдсан):

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
        --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

### Үр дүн

| Үзүүлэлт | Утга | Эх сурвалж |
|---|---|---|
| Үүссэн тест | 26 (25 passed, 1 xfailed) | results/pytest-pynguin.txt |
| Line хамралт | 38/39 = 97.4% | results/cov-pynguin.json (covpct.py) |
| Branch хамралт | 29/30 = 96.7% | results/cov-pynguin.json (covpct.py) |
| Хамрагдаагүй | calc.py 53-р мөр (`return 70`) | results/pytest-pynguin.txt, Missing багана |

53-р мөр бол `scholarship`-ийн `gpa >= 3.4 and credits >= 12` салаа. Pynguin gpa нь
3.4-3.8 хооронд, credits нь 12-оос дээш байх оролтыг олоогүй.

### Үүссэн тестүүдийн ажиглалт

**1. `test_0`: энгийн, спектэй таарсан тест.**

```python
var_0 = calc_.letter_grade(score=66.53)
assert var_0 == "D"
```

66.53 нь спекийн 60-69.99 мужид багтдаг тул "D" зөв. Гэхдээ Pynguin энэ утгыг
санамсаргүй сонгосон бөгөөд `assert` нь функцийн тухайн үед буцаасан утгыг л хуулсан.
Спецификацаас үүдсэн хүлээлт биш. Хүн энд 59.99, 60, 89.99, 90 гэх мэт заагийн утгуудыг
сонгоно.

**2. `test_2`, `test_3`, `test_15`: спекийн гаднах төрлийн оролт.**

```python
var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)
assert var_32 == 0
```

`calc.py`-д type hint байхгүй тул Pynguin `gpa_val=False`, `has_violation=None` гэх мэт
утгыг өгсөн. Python-д `False == 0` тул функц алдаагүй ажиллаж 0 буцаасан. Спекэд
gpa нь 0-4 хоорондох тоо байх ёстой тул энэ оролт утгагүй, харин assertion нь түүнийг
«зөв» гэж хадгалсан. Хүн ийм тест бичихгүй.

**3. `test_3`, `test_4`, `test_5`, `test_9`: нэг функцийн гаралтыг өөр функцэд дамжуулсан.**

```python
var_32 = calc_.scholarship(gpa_val=False, credits=687.16, has_violation=None)   # = 0
var_41 = calc_.total_score(att=var_32, lab=var_32, quiz1=var_32, quiz2=var_32, exam=var_32)
assert var_41 == 0
```

`scholarship`-ийн 0 гаралтыг `total_score`-ийн бүх талбарт өгсөн. Энэ нь санамсаргүй
хайлтын шинж чанар бөгөөд оролтууд нь хоорондоо утга учиргүй холбогдсон байна. Зөвхөн
кодын мөр ажиллуулахад тустай, домайны утгыг шалгадаггүй.

**4. `total_score`-ийн тест.** `total_score` дээрх 9 тестийн дөрөв нь бүх талбар 0 байх
оролтыг шалгасан (`test_3`, `test_4`, `test_5`: үр дүн 0, `test_24`: `lab=0`). Үлдсэн нь
ValueError шидэх тест (`pytest.raises`). Эдгээрийн `lab` талбарын утгууд нь `1500.2`,
`-3064`, `True`, `0` ба бусад нь төрөл утгагүй объект (`float`, `list`, `hash`) юм.
Спекийн дээд заагийн (лаб 0-40) ойролцоох утга, жишээ нь 40 орчим, аль ч тестэд ороогүй.
Шалтгаан нь Pynguin хамралтыг (мөр, салаа) хөөдөг: `lab > 50` нөхцөл нь `1500.2` гэх мэт
хол утгаар аль хэдийн хамрагдсан тул заагийн утгыг тусгайлан хайх шалтгаан гарахгүй.

**5. `test_1`, `test_14`, `test_16`: ValueError гарсан шалтгаан санамсаргүй.**

```python
with pytest.raises(ValueError):
    calc_.gpa(scores=b"A\x10\x0e\xc6m\x06\xea\xd4")
```

`bytes`-ийг давтахад 0-255 хоорондох бүхэл тоонууд гарна. Тэдний нэг нь 100-аас их
(`0xc6` = 198) тул `letter_grade` ValueError шидсэн. Спекийн «хоосон жагсаалт → ValueError»
гэсэн замаар биш, санамсаргүйгээр гарсан ValueError.

### `xfail(strict=True)` тохиолдол: `test_10`

```python
@pytest.mark.xfail(strict=True)
def test_10():
    var_43 = calc_.gpa(scores=[True])
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores=complex(477.29347, -1331.5268783))
```

Сүүлийн мөрөнд `gpa`-д `complex` тоо өгсөн. `complex` нь давтагдахгүй тул
`for s in scores` үед **TypeError** гарна (ValueError биш). Pynguin энэ тестийг
`pytest.raises(ValueError)`-аар бичиж чадаагүй, учир нь гарсан exception нь ValueError
биш. Тиймээс түүнийг `xfail(strict=True)`-ээр тэмдэглэсэн. Энэ нь **кодод алдаа олсон
гэсэн үг биш**: спекэд `gpa` нь тоон жагсаалт хүлээн авна гэж заасан, тоон бус төрөл
өгөх нь спекээс гадуур оролт. Pynguin гарсан exception-ийг л хэмжсэн.
`strict=True` учир хэрэв тест ногоон болбол (XPASS) pytest үүнийг алдаа гэж үзнэ.

### Асуулт: Pynguin нуугдсан алдааг олсон уу?

**Олоогүй.** Гурван шалтгаантай:

1. Pynguin-ий assertion нь функцийн одоогийн гаралтыг хадгалдаг (regression). Спекийг
   мэддэггүй тул «буруу» гэж хэлж чадахгүй. Кодын зан төлөв спекээс зөрсөн ч тест нь
   түүнийг «зөв» гэж хадгална.
2. Хайлтын зорилго нь хамралт (мөр, салаа). `total_score` дээр өргөн мужаас гадуурх
   утга (`1500.2`, `-3064`, `396`, `-763`) нэг нөхцөлийг хамраад дууссан, спекийн заагийн
   ойролцоох утгыг Pynguin тусгайлан хайгаагүй.
3. Тестийн оролтын хагас нь утгагүй төрөл (`bool`, `bytes`, `None`, `float` класс) тул
   үр дүнд хэрэг болох domain-ийн тест цөөн.

Энэ ажиллуулалтад алдаатай зан төлөвийг «зөв» гэж assert хийсэн тест **олдоогүй**
(дээрх тест бүрийн assertion нь спектэй зөрөхгүй), гэхдээ зөрөх тохиолдлыг шалгахыг
оролдсон ч үгүй.

**Өндөр хамралт ямар утгатай вэ.** 97.4% line, 96.7% branch нь кодын бараг бүх мөр
ажилласныг л харуулна. Ажилласан мөр спекийн дагуу зөв үр дүн өгсөн эсэхийг хамралт
хэлдэггүй. Заагийн утгыг тусгайлан сонгоогүй тул нуугдсан алдаа энэ өндөр хамралтын
дор үлдэж болно. Иймд хамралт өндөр байх нь алдаагүйн нотолгоо биш.

## Хэсэг B: Hypothesis

## Хэсэг C: LLM

## Харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | | | |
| AI 1 | | | |
| AI 2 | | | |

## Дүгнэлт

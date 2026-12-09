#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_22 = calc_.letter_grade(score=True)
    assert var_22 == "F"


def test_1():
    var_6 = str
    var_29 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_29 == 0
    var_30 = calc_.scholarship(gpa_val=var_29, credits=3.8, has_violation=var_29)
    assert var_30 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x01])\xea\x99\xa6")


def test_3():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2855,
            lab=None,
            quiz1=False,
            quiz2=lambda *args, **kwargs: [],
            exam=calc_.letter_grade,
        )


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b":\x857r\xdaW\xfdg\xcfj\xdb\xb8\x01t\n6\x9b")


def test_5():
    var_82 = True
    var_83 = calc_.scholarship(
        gpa_val=var_82, credits=var_82, has_violation={var_82, True, var_82}
    )
    assert var_83 == 0
    var_84 = calc_.total_score(
        att=var_83, lab=var_83, quiz1=var_82, quiz2=var_82, exam=var_83
    )
    assert var_84 == 2


def test_6():
    var_133 = calc_.scholarship(gpa_val=3.8, credits=2744.62, has_violation=[])
    assert var_133 == 100
    var_146 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_133,
            lab=var_146,
            quiz1={},
            quiz2=var_133,
            exam="Ирц 0-10 хоорондДүнгүй голч бодох боломжгүйСорил 0-10 хооронд",
        )


def test_7():
    var_106 = calc_.scholarship(gpa_val=4, credits=False, has_violation=None)
    assert var_106 == 50


def test_8():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=218, credits=1719.65, has_violation=var_0)


def test_9():
    var_9 = calc_.gpa(scores=(True,))
    assert var_9 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(True, -2448, 1316.6))


def test_11():
    var_6 = []
    var_76 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_76 == 0
    var_77 = calc_.scholarship(
        gpa_val=var_76, credits=var_76, has_violation={var_76, True, var_76}
    )
    assert var_77 == 0
    var_78 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_76, quiz2=var_76, exam=var_77
    )
    assert var_78 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2645.31, credits=set(), has_violation=-2140.39)


def test_12():
    var_6 = complex
    var_7 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_7 == 0


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"U\x83\xcab\x1f\xe6\x87\xe6\xa8 \xbe\xaar\xc3\x97")


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"6GfnRjz\x1f\xa9~\xbb")


def test_15():
    var_6 = bool
    var_7 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_7 == 0
    var_17 = 1193
    with pytest.raises(ValueError):
        calc_.total_score(att=var_7, lab=var_17, quiz1=var_17, quiz2=var_6, exam={})


def test_16():
    var_6 = []
    var_25 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_25 == 0


def test_17():
    var_6 = bool
    var_25 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_25 == 0
    var_26 = calc_.scholarship(gpa_val=var_25, credits=3.8, has_violation=var_25)
    assert var_26 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_25, lab=-3896, quiz1=var_6, quiz2=var_25, exam=var_6)


def test_18():
    var_6 = dict
    var_20 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_20 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3.0, credits=-128.5, has_violation=var_20)


def test_19():
    var_6 = float
    var_23 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_23, lab=var_23, quiz1=-1152, quiz2={"F": var_23}, exam=var_23
        )


def test_20():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"A\x898\xd6\xbeT,\xa5\x9f\xc2\xf0\xd3S\xc2\xf4X")


def test_21():
    var_6 = []
    var_48 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_48 == 0
    var_54 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_54, lab=var_54, quiz1=388.76, quiz2=439, exam=var_48)


def test_22():
    var_6 = []
    var_65 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    assert var_65 == 0
    var_66 = calc_.scholarship(gpa_val=True, credits=3014.8, has_violation=var_6)
    var_67 = calc_.total_score(
        att=var_66, lab=var_66, quiz1=var_65, quiz2=var_65, exam=var_66
    )
    assert var_67 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_66, lab=var_67, quiz1=var_66, quiz2=-1315, exam=-2488.99
        )


def test_23():
    var_93 = True
    var_94 = calc_.scholarship(
        gpa_val=var_93, credits=var_93, has_violation={var_93, True, var_93}
    )
    assert var_94 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_94, lab=var_93, quiz1=var_94, quiz2=var_94, exam=-1158
        )


def test_24():
    var_6 = ["C/pFIG-'3G1r"]
    var_108 = False
    var_109 = calc_.scholarship(
        gpa_val=var_108, credits=var_108, has_violation={var_108, True, var_108}
    )
    assert var_109 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_109, lab=var_108, quiz1=False, quiz2=2902, exam=var_6)


def test_25():
    var_137 = 1808
    var_138 = calc_.scholarship(gpa_val=3.4, credits=var_137, has_violation=False)
    assert var_138 == 70


def test_26():
    var_93 = True
    var_133 = calc_.scholarship(gpa_val=4, credits=False, has_violation=None)
    assert var_133 == 50
    var_141 = calc_.scholarship(gpa_val=var_93, credits=var_93, has_violation=None)
    assert var_141 == 0
    var_142 = 551
    with pytest.raises(ValueError):
        calc_.total_score(att=var_141, lab=var_93, quiz1=var_93, quiz2=1, exam=var_142)

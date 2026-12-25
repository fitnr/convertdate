# -*- coding: utf-8 -*-
from convertdate import islamic

from . import CalTestCase


class TestIslamic(CalTestCase):
    def test_reflexive(self):
        # JD range spans both sides of the Hijri epoch (JD 1948439.5)
        self.reflexive(islamic, dates=range(1948000, 1949000, 25))

    def test_from_jd_before_epoch(self):
        # #60: the day before 1 Muharram 1 AH falls in computational
        # year 0, which is 1 BH in historical notation
        assert islamic.from_jd(1948434) == (0, 12, 25)
        assert islamic.to_jd(1, 1, 1) == 1948439.5

    def test_format_ah(self):
        assert islamic.format(1, 1, 1) == "1 al-Muḥarram 1"
        assert islamic.format(1445, 9, 1) == "1 Ramaḍān 1445"
        assert islamic.format(1445, 9, 1, style="short") == "1445/9/1"

    def test_format_bh(self):
        # #60: format() converts years <= 0 to BH notation, mirroring
        # the BCE handling in the gregorian and julian modules
        assert islamic.format(0, 12, 25) == "25 Zū al-Ḥijjah 1 BH"
        assert islamic.format(-1, 1, 1) == "1 al-Muḥarram 2 BH"
        assert islamic.format(-52, 1, 1) == "1 al-Muḥarram 53 BH"
        assert islamic.format(0, 12, 25, style="short") == "1/12/25 BH"

    def test_format_bad_style(self):
        with self.assertRaises(ValueError):
            islamic.format(1445, 9, 1, style="wide")

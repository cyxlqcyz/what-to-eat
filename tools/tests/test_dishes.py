"""Data checks for the dish list (tools/dishes.py) and the files generated from it.

Run from the repo root:  python3 -m unittest discover -s tools/tests -v
Needs: pip install opencc-python-reimplemented
"""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

import dishes  # noqa: E402

ROWS = dishes.build()
EN, ZS, ZT, CU, TG = range(5)


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding='utf-8') as f:
        return f.read()


def strip(text, phrases):
    for p in phrases:
        text = text.replace(p, '')
    return text


# Words that mean the dish has meat or seafood. Phrases in the *_OK lists are
# removed first, because they contain a meat character but are not meat
# (牛油果 = avocado, 鸡蛋 = egg, 希腊 = Greece).
MEAT_ZH = ['肉', '鸡', '鸭', '鹅', '鱼', '虾', '蟹', '牛', '羊', '猪', '排骨', '火腿', '培根', '腊', '肠',
           '蚝', '贝', '鳗', '鱿', '蛤', '螺', '海鲜', '叉烧', '卤', '骨', '鲍', '参']
MEAT_ZH_OK = ['牛油果', '鸡蛋', '贝果', '希腊', '鸡毛菜', '牛奶', '鸭屎香']
MEAT_EN = ['chicken', 'beef', 'pork', 'lamb', 'mutton', 'fish', 'shrimp', 'prawn', 'crab', 'crawfish', 'lobster',
           'duck', 'goose', 'bacon', 'ham', 'sausage', 'brisket', 'ribs?', 'lox', 'salmon', 'tuna', 'eel', 'oyster',
           'clam', 'squid', 'octopus', 'turkey', 'chorizo', 'pepperoni', 'meat', 'anchov(y|ies)', 'steak',
           'carnitas', 'barbacoa', 'al pastor', 'char siu', 'katsu', 'tonkotsu', 'gyro', 'shawarma', 'kebab',
           'satay', 'bulgogi', 'galbi', 'unagi', 'sashimi', 'sushi', 'poke', 'pho', 'wings?', 'tenders',
           'meatballs?', 'hot dog', 'burger']
MEAT_EN_OK = ['veggie burger']
NOT_VEGAN_ZH = ['蛋', '奶', '芝士', '黄油', '酸奶', '蜂蜜', '奶酪', '挞']
NOT_VEGAN_EN = ['egg', 'cheese', 'milk', 'butter', 'cream', 'yogurt', 'paneer', 'ghee', 'honey', 'queso',
                'custard', 'pancakes?', 'tarts?']
NOT_VEGAN_EN_OK = ['soy milk', 'oat milk', 'coconut milk']

# Common versions use meat or lard, so they must stay untagged (see CLAUDE.md).
KNOWN_NOT_VEG = ['麻婆豆腐', '鱼香茄子', '干煸四季豆', '家常豆腐', '麻辣香锅',
                 '葱油饼', '蛋挞', '菠萝包配奶茶', '豆子米饭卷饼', '蘑菇烩饭']


def has_word(name, words):
    name = name.lower()
    return [w for w in words if re.search(r'\b' + w + r'\b', name)]


class Fields(unittest.TestCase):
    def test_count_is_sane(self):
        self.assertGreater(len(ROWS), 200)

    def test_rows_have_five_string_fields(self):
        # [English, 简体, 繁體, cuisine, tags]. No price: it can't match across cities.
        for r in ROWS:
            self.assertEqual(len(r), 5, r)
            self.assertTrue(all(isinstance(x, str) for x in r), r)

    def test_names_are_present_and_clean(self):
        for r in ROWS:
            for i in (EN, ZS, ZT):
                self.assertTrue(r[i], r)
                self.assertEqual(r[i], r[i].strip(), r)
                self.assertNotIn('  ', r[i], r)
                self.assertNotIn('|', r[i], r)

    def test_english_name_is_ascii(self):
        for r in ROWS:
            self.assertTrue(r[EN].isascii(), r)

    def test_chinese_names_are_chinese(self):
        for r in ROWS:
            for i in (ZS, ZT):
                self.assertRegex(r[i], r'[一-鿿]', r)
                self.assertFalse(re.search(r'[A-Za-z]', r[i]), r)

    def test_cuisine_is_known(self):
        for r in ROWS:
            self.assertIn(r[CU], dishes.CUISINES, r)

    def test_tags_are_known_and_not_repeated(self):
        for r in ROWS:
            self.assertLessEqual(set(r[TG]), set(dishes.TAGS), r)
            self.assertEqual(len(r[TG]), len(set(r[TG])), r)

    def test_breakfast_only_is_not_also_breakfast(self):
        for r in ROWS:
            self.assertFalse('b' in r[TG] and 'B' in r[TG], r)


class Unique(unittest.TestCase):
    def check(self, i):
        seen = {}
        for r in ROWS:
            self.assertNotIn(r[i], seen, f'{r[i]!r} used by {seen.get(r[i])} and {r[EN]}')
            seen[r[i]] = r[EN]

    def test_english_unique(self):
        self.check(EN)

    def test_english_unique_ignoring_case(self):
        names = [r[EN].lower() for r in ROWS]
        self.assertEqual(len(names), len(set(names)))

    def test_simplified_unique(self):
        self.check(ZS)

    def test_traditional_unique(self):
        self.check(ZT)


class Traditional(unittest.TestCase):
    def test_traditional_is_fully_converted(self):
        # Running s2tw again must change nothing: any simplified character left over would be converted.
        from opencc import OpenCC
        cc = OpenCC('s2tw')
        for r in ROWS:
            self.assertEqual(cc.convert(r[ZT]), r[ZT], r)

    def test_noodle_character(self):
        # 面 (face) → 麵 (noodles) in every dish name.
        for r in ROWS:
            self.assertNotIn('面', r[ZT], r)
            if '面' in r[ZS]:
                self.assertIn('麵', r[ZT], r)

    def test_manual_fixes_applied(self):
        for r in ROWS:
            for bad in ('幹炒', '總彙'):
                self.assertNotIn(bad, r[ZT], r)


class DietTags(unittest.TestCase):
    """Conservative diet tags: no meat in vegetarian dishes, no egg/dairy in vegan, no seafood in vegetarian."""

    def test_vegan_implies_vegetarian(self):
        for r in ROWS:
            if 'g' in r[TG]:
                self.assertIn('v', r[TG], r)

    def test_vegetarian_has_no_meat(self):
        for r in ROWS:
            if 'v' not in r[TG]:
                continue
            zh = strip(r[ZS], MEAT_ZH_OK)
            self.assertEqual([w for w in MEAT_ZH if w in zh], [], r)
            self.assertEqual(has_word(strip(r[EN].lower(), MEAT_EN_OK), MEAT_EN), [], r)

    def test_vegan_has_no_egg_or_dairy(self):
        for r in ROWS:
            if 'g' not in r[TG]:
                continue
            self.assertEqual([w for w in NOT_VEGAN_ZH if w in r[ZS]], [], r)
            self.assertEqual(has_word(strip(r[EN].lower(), NOT_VEGAN_EN_OK), NOT_VEGAN_EN), [], r)

    def test_seafood_is_not_vegetarian(self):
        for r in ROWS:
            if 'f' in r[TG]:
                self.assertNotIn('v', r[TG], r)

    def test_halal_tag_is_gone(self):
        # m (halal-style) was removed at the owner's request on 2026-12-07.
        self.assertNotIn('m', dishes.TAGS)

    def test_known_meat_based_dishes_are_not_vegetarian(self):
        by_zh = {r[ZS]: r for r in ROWS}
        for zh in KNOWN_NOT_VEG:
            if zh in by_zh:
                self.assertNotIn('v', by_zh[zh][TG], by_zh[zh])
        self.assertIn('麻婆豆腐', by_zh)
        self.assertIn('鱼香茄子', by_zh)

    def test_some_of_every_diet_tag(self):
        for t in 'vgpfk':
            self.assertTrue(any(t in r[TG] for r in ROWS), t)


class Drinks(unittest.TestCase):
    """Tag d marks a drink; the Type filter (Both / Food only / Drinks only) uses it."""

    def test_drink_tag_exists_and_is_used(self):
        self.assertIn('d', dishes.TAGS)
        self.assertGreaterEqual(sum('d' in r[TG] for r in ROWS), 30)

    def test_drinks_are_not_food_tags(self):
        # Spicy, high-protein, seafood, snack and breakfast-only describe food, not drinks.
        for r in ROWS:
            if 'd' in r[TG]:
                self.assertFalse(set(r[TG]) & set('spfkB'), r)

    def test_every_drink_is_iced_or_hot_and_only_drinks_are(self):
        for r in ROWS:
            if 'd' in r[TG]:
                self.assertTrue(set(r[TG]) & set('iw'), r)
            else:
                self.assertFalse(set(r[TG]) & set('iw'), r)

    def test_web_and_app_know_the_iced_hot_filter(self):
        self.assertIn("S.temp==='iced'", read('tools', 'app.template.html'))
        self.assertIn('s.temp == "iced"', read('apps', 'WhatToEat', 'AppModel.swift'))

    def test_web_and_app_know_the_drink_filter(self):
        html = read('tools', 'app.template.html')
        self.assertIn("S.kind==='drink'", html)
        self.assertIn("S.kind==='food'", html)
        self.assertIn('s.kind == "drink"', read('apps', 'WhatToEat', 'AppModel.swift'))


class GeneratedFiles(unittest.TestCase):
    """The committed outputs must match what dishes.py builds now. Fix: python3 tools/dishes.py"""

    def test_app_json_in_sync(self):
        self.assertEqual(read('apps', 'WhatToEat', 'dishes.json'), dishes.to_json(ROWS),
                         'apps/WhatToEat/dishes.json is stale: run python3 tools/dishes.py')

    def test_index_html_in_sync(self):
        self.assertEqual(read('index.html'), dishes.render_index(ROWS),
                         'index.html is stale: run python3 tools/dishes.py')

    def test_template_has_one_placeholder(self):
        self.assertEqual(read('tools', 'app.template.html').count('__DATA__'), 1)

    def test_claude_md_count(self):
        # CLAUDE.md states the dish count per cuisine; keep it true.
        from collections import Counter
        m = re.search(r'Current count: (\d+) dishes \(([^)]*)\)', read('CLAUDE.md'))
        self.assertIsNotNone(m)
        self.assertEqual(int(m.group(1)), len(ROWS), 'update the count in CLAUDE.md')
        stated = {k: int(v) for k, v in re.findall(r'(\w+) (\d+)', m.group(2))}
        self.assertEqual(stated, dict(Counter(r[CU] for r in ROWS)), 'update the per-cuisine counts in CLAUDE.md')


class WebAndAppAgree(unittest.TestCase):
    """The web page (also the Windows app) and the native app carry their own region tables. Keep them equal."""

    @classmethod
    def setUpClass(cls):
        cls.web = read('tools', 'app.template.html')
        cls.swift = read('apps', 'WhatToEat', 'Regions.swift')

    @staticmethod
    def keys(s):
        return re.findall(r"'?\"?(\w+)'?\"?", s)

    def web_regions(self):
        body = re.search(r'const REG = \{(.*?)\n\};', self.web, re.S).group(1)
        out = {}
        for cc, lang, dine, deliv in re.findall(
                r"(\w+):\{l:'(\w+)',dine:\[([^\]]*)\],deliv:\[([^\]]*)\]\}", body):
            out[cc] = (lang, self.keys(dine), self.keys(deliv))
        return out

    def swift_regions(self):
        out = {}
        for cc, lang, dine, deliv in re.findall(
                r'"(\w+)": Region\(lang: \.(\w+), dine: \[([^\]]*)\], deliv: \[([^\]]*)\]\)', self.swift):
            out[cc] = (lang, self.keys(dine), self.keys(deliv))
        return out

    def test_regions_match(self):
        web, swift = self.web_regions(), self.swift_regions()
        self.assertEqual(len(web), 10)
        self.assertEqual(web, swift)

    def test_link_apps_match(self):
        web = set(re.findall(r'^ (\w+):\{n:', self.web, re.M))
        swift = set(re.findall(r'^\s+"(\w+)": LinkApp\(', self.swift, re.M))
        self.assertGreater(len(web), 15)
        self.assertEqual(web, swift)

    def test_china_and_us_show_exactly_ethans_apps(self):
        r = self.web_regions()
        self.assertEqual(r['CN'][1:], (['dp', 'amap'], ['mt', 'ele']))
        self.assertEqual(r['US'][1:], (['yelp', 'gmaps'], ['dd', 'ue']))
        self.assertIn("ele:{n:'淘宝闪购'", self.web)  # 饿了么 was renamed

    def test_other_regions_offer_google_maps_doordash_and_uber_eats(self):
        for cc, (_, dine, deliv) in self.web_regions().items():
            if cc == 'CN':
                continue
            self.assertIn('gmaps', dine, cc)
            self.assertIn('dd', deliv, cc)
            self.assertIn('ue', deliv, cc)

    def test_no_price_left_in_web_page(self):
        for word in ('fPrice', 'ePr', 'S.price', '.cur'):
            self.assertNotIn(word, self.web)

    def test_country_map_matches(self):
        web = dict(re.findall(r"(\w+):'(\w+)'", re.search(r'const CC = \{([^}]*)\}', self.web).group(1)))
        body = re.search(r'countryMap = \[(.*?)\]', self.swift, re.S).group(1)
        swift = dict(re.findall(r'"(\w+)": "(\w+)"', body))
        self.assertEqual(web, swift)

    def test_presets_match(self):
        web = re.findall(r"\['([^']+)','(\w+)'\]", re.search(r'const PRESETS = \[(.*)\];', self.web).group(1))
        body = re.search(r'presets: \[\(city: String, cc: String\)\] = \[(.*?)\n    \]', self.swift, re.S).group(1)
        swift = re.findall(r'\("([^"]+)", "(\w+)"\)', body)
        self.assertEqual(web, swift)


if __name__ == '__main__':
    unittest.main()

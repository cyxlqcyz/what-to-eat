# Dish database. Format: English | 简体 | cuisine | tags | price(1-3)
# tags: b=good for breakfast, B=breakfast only, n=late-night, s=spicy,
#       l=light 清淡, h=healthy, v=vegetarian, g=vegan, p=high protein, m=halal-style
RAW = """
Grilled Fish|烤鱼|cn|s n p|2
Mala Hot Pot|麻辣火锅|cn|s n p|2
Clear-Broth Hot Pot|清汤火锅|cn|l n p|2
Chaoshan Beef Hot Pot|潮汕牛肉火锅|cn|l h p|2
Malatang|麻辣烫|cn|s n|1
Mapo Tofu|麻婆豆腐|cn|s|1
Kung Pao Chicken|宫保鸡丁|cn|s p|1
Boiled Fish in Chili Oil|水煮鱼|cn|s p|2
Spicy Dry Pot|麻辣干锅|cn|s|2
Dan Dan Noodles|担担面|cn|s|1
Chongqing Noodles|重庆小面|cn|s b|1
Spicy Crawfish|麻辣小龙虾|cn|s n|2
Hunan Chili Pork|辣椒炒肉|cn|s|1
Fish Head with Chopped Chili|剁椒鱼头|cn|s p|2
Twice-Cooked Pork|回锅肉|cn|s|1
Saliva Chicken|口水鸡|cn|s p|1
Xiaolongbao|小笼包|cn|b|1
Shengjian Bao|生煎包|cn|b|1
Scallion Oil Noodles|葱油拌面|cn|b|1
Red-Braised Pork|红烧肉|cn||2
Sweet & Sour Spare Ribs|糖醋小排|cn||2
Wontons|馄饨|cn|b n l|1
Jianbing|煎饼果子|cn|B|1
Congee|粥|cn|b n l h|1
Soy Milk & Youtiao|豆浆油条|cn|B v g|1
Scallion Pancake|葱油饼|cn|b v|1
Dim Sum|广式早茶|cn|b|2
Rice Noodle Rolls|肠粉|cn|b l|1
Char Siu Rice|叉烧饭|cn||1
Roast Goose Rice|烧鹅饭|cn||2
Clay Pot Rice|煲仔饭|cn||2
Wonton Noodles|云吞面|cn|n l|1
Beef Chow Fun|干炒牛河|cn|n|1
Peking Duck|北京烤鸭|cn|p|3
Dumplings|饺子|cn|n|1
Lanzhou Beef Noodles|兰州牛肉面|cn|b m p|1
Lamb Skewers|羊肉串|cn|s n m p|1
Big Plate Chicken|大盘鸡|cn|s m p|2
Oil-Splashed Noodles|油泼面|cn|s v g|1
Rou Jia Mo|肉夹馍|cn||1
Zha Jiang Mian|炸酱面|cn||1
Cumin Lamb|孜然羊肉|cn|s m p|2
Chinese BBQ Skewers|烧烤撸串|cn|s n|2
Tomato & Egg Rice|番茄炒蛋饭|cn|l v|1
Yangzhou Fried Rice|扬州炒饭|cn|n|1
General Tso's Chicken|左宗棠鸡|cn||1
Orange Chicken|橙香鸡|cn||1
Beef & Broccoli|西兰花炒牛肉|cn|h p|1
Luosifen|螺蛳粉|cn|s n|1
Guilin Rice Noodles|桂林米粉|cn|s|1
Crossing-the-Bridge Noodles|过桥米线|cn|l|1
Hainanese Chicken Rice|海南鸡饭|cn|l h p|1
Braised Beef Noodles|红烧牛肉面|cn|p|1
Braised Pork Rice|卤肉饭|cn||1
Hairy Crab|大闸蟹|cn|l p|3
Drunken Chicken|醉鸡|cn|l p|2
Shanghai Pork Chop|上海炸猪排|cn||1
Shanghai Fried Noodles|上海粗炒|cn|n|1
Yellow Croaker Noodles|黄鱼面|cn|l|2
Steamed Fish|清蒸鱼|cn|l h p|2
White-Cut Chicken|白切鸡|cn|l h p|2
Di San Xian|地三鲜|cn|v g|1
Stir-Fried Greens|清炒时蔬|cn|l h v g|1
Smashed Cucumber Salad|拍黄瓜|cn|l h v g|1
Buddha's Delight|罗汉斋|cn|l h v g|2
Steamed Egg Custard|鸡蛋羹|cn|l h v|1
Savory Tofu Pudding|咸豆花|cn|B|1
Buffalo Wings|水牛城辣鸡翅|us|s n p|2
Texas Brisket|德州烟熏牛胸肉|us|p|2
Smoked Pork Ribs|烟熏猪肋排|us|p|2
Pulled Pork Sandwich|手撕猪肉三明治|us||1
Texas Chili|德州辣肉酱|us|s p|1
Cheeseburger|芝士汉堡|us|n|1
Southern Fried Chicken|美式炸鸡|us|n p|1
Nashville Hot Chicken|纳什维尔辣炸鸡|us|s|1
Chicken Tenders|炸鸡柳|us|n|1
Mac & Cheese|芝士通心粉|us|v|1
Chicken-Fried Steak|乡村炸牛排|us||2
Philly Cheesesteak|费城芝士牛肉堡|us||1
Hot Dog|热狗|us|n|1
Ribeye Steak|肋眼牛排|us|p|3
Pancakes|美式松饼|us|B v|1
Biscuits & Gravy|饼干配肉汁|us|B|1
Chicken & Waffles|炸鸡配华夫饼|us|b|2
Bagel & Lox|三文鱼贝果|us|B|1
Kolaches|捷克馅饼|us|B|1
Avocado Toast|牛油果吐司|us|b l h v|1
Club Sandwich|总汇三明治|us||1
Caesar Salad|凯撒沙拉|us|l|1
Cobb Salad|科布沙拉|us|h p|2
Grilled Salmon Salad|烤三文鱼沙拉|us|l h p|2
Grilled Chicken Bowl|烤鸡肉饭碗|us|h p|1
Veggie Burger|素食汉堡|us|h v|1
Poke Bowl|夏威夷波奇饭|us|l h p|2
Clam Chowder|蛤蜊浓汤|us||2
Lobster Roll|龙虾卷|us|p|3
Pepperoni Pizza|意式辣香肠披萨|us|n|1
Cajun Crawfish Boil|卡津小龙虾|us|s|2
Gumbo|秋葵浓汤|us|s|2
Shrimp Po' Boy|炸虾三明治|us||1
Shrimp & Grits|鲜虾玉米粥|us||2
Fried Catfish|炸鲶鱼|us||1
Fajitas|铁板法士达|mx|p|2
Tacos al Pastor|墨西哥烤肉塔可|mx|n|1
Birria Tacos|墨西哥炖肉塔可|mx|s n|1
Breakfast Tacos|早餐塔可|mx|B|1
Cheese Enchiladas|芝士恩奇拉达|mx|v|1
Queso & Chips|芝士酱玉米片|mx|n v|1
Burrito|墨西哥卷饼|mx|n|1
Bean & Rice Burrito|豆子米饭卷饼|mx|v|1
Cheese Quesadilla|墨西哥芝士薄饼|mx|n v|1
Burrito Bowl|墨西哥饭碗|mx|h p|1
Carne Asada|墨西哥烤牛排|mx|p|2
Tamales|墨西哥粽子|mx||1
Tortilla Soup|墨西哥玉米饼汤|mx|l|1
Tonkotsu Ramen|豚骨拉面|jp|n|2
Sushi|寿司|jp|l h p|2
Sashimi|刺身|jp|l h p|3
Tonkatsu|日式炸猪排|jp||2
Udon|乌冬面|jp|l|1
Japanese Curry Rice|日式咖喱饭|jp||1
Gyudon|牛丼|jp|b n|1
Yakitori|日式烤串|jp|n p|2
Sukiyaki|寿喜烧|jp|p|3
Unagi Don|鳗鱼饭|jp|p|3
Vegetable Tempura|蔬菜天妇罗|jp|v|2
Onigiri|饭团|jp|b l|1
Korean BBQ|韩式烤肉|kr|n p|2
Korean Fried Chicken|韩式炸鸡|kr|n|2
Bibimbap|石锅拌饭|kr|h|1
Kimchi Stew|泡菜汤|kr|s|1
Tteokbokki|辣炒年糕|kr|s n|1
Army Stew|部队锅|kr|s n|2
Soft Tofu Stew|嫩豆腐汤|kr|s l|1
Naengmyeon|韩式冷面|kr|l|1
Pho|越南河粉|sea|b n l h|1
Banh Mi|越南法棍三明治|sea|b|1
Viet-Cajun Crawfish|越式卡津小龙虾|sea|s|2
Vermicelli Bowl|越南米线拌|sea|l h|1
Fresh Spring Rolls|越南春卷|sea|l h|1
Pad Thai|泰式炒河粉|sea||1
Tom Yum Soup|冬阴功汤|sea|s l|1
Green Curry|泰式绿咖喱|sea|s|1
Pad Kra Pao|泰式打抛饭|sea|s|1
Thai Papaya Salad|青木瓜沙拉|sea|s l h|1
Laksa|叻沙|sea|s|1
Nasi Lemak|椰浆饭|sea|m|1
Satay|沙爹串|sea|m p|1
Spaghetti Bolognese|肉酱意面|west||1
Carbonara|培根蛋酱意面|west||2
Margherita Pizza|玛格丽特披萨|west|v|1
Lasagna|意式千层面|west||2
Mushroom Risotto|蘑菇烩饭|west|v|2
Pasta Primavera|时蔬意面|west|l v|1
Fish & Chips|炸鱼薯条|west||1
Greek Salad|希腊沙拉|west|l h v|1
Chicken Shawarma|鸡肉沙威玛|west|m p|1
Lamb Kebab Plate|烤羊肉卡巴布|west|m p|2
Falafel Wrap|鹰嘴豆丸子卷|west|h v g|1
Hummus Plate|鹰嘴豆泥拼盘|west|l h v g|1
Butter Chicken|印度黄油鸡|west||2
Chana Masala|印度咖喱鹰嘴豆|west|s v g|1
Chongqing Spicy Chicken|辣子鸡|cn|s p|2
Fuqi Feipian|夫妻肺片|cn|s p|2
Maoxuewang|毛血旺|cn|s|2
Water-Boiled Beef|水煮牛肉|cn|s p|2
Fish-Fragrant Shredded Pork|鱼香肉丝|cn|s|1
Fish-Fragrant Eggplant|鱼香茄子|cn|s|1
Dry-Fried Green Beans|干煸四季豆|cn|s|1
Chuan Chuan Xiang|串串香|cn|s n|1
Pickled-Cabbage Fish|酸菜鱼|cn|s p|2
Mala Xiang Guo|麻辣香锅|cn|s|2
Sichuan Cold Noodles|四川凉面|cn|s|1
Wontons in Chili Oil|红油抄手|cn|s|1
Zhong Dumplings|钟水饺|cn|s|1
Spicy Rabbit Head|麻辣兔头|cn|s n|1
Mao's Red-Braised Pork|毛氏红烧肉|cn||2
Changsha Stinky Tofu|长沙臭豆腐|cn|s n|1
Hunan Rice Noodles|湖南米粉|cn|s b|1
Cured Pork with Garlic Sprouts|蒜苗炒腊肉|cn|s|1
Shrimp Dumplings|虾饺|cn|b l|2
Siu Mai|烧卖|cn|b|1
Char Siu Bao|叉烧包|cn|b|1
Egg Tarts|蛋挞|cn|b v|1
Salt & Pepper Shrimp|椒盐虾|cn|p|2
Crispy Roast Pork|脆皮烧肉|cn|p|2
Soy Sauce Chicken|豉油鸡|cn|p|2
Beef Brisket Noodles|牛腩面|cn|p|1
Cantonese Slow-Cooked Soup|广式老火汤|cn|l h|2
Steamed Ribs with Black Bean|豉汁蒸排骨|cn|b|1
Pineapple Bun & Milk Tea|菠萝包配奶茶|cn|B v|1
Baked Pork Chop Rice|焗猪扒饭|cn||1
Typhoon Shelter Crab|避风塘炒蟹|cn|s p|3
Braised Lion's Head Meatballs|红烧狮子头|cn||2
Shanghai Smoked Fish|上海熏鱼|cn||1
Shanghai Stir-Fried Rice Cakes|上海炒年糕|cn||1
Shanghai Vegetable Rice|菜饭|cn||1
Pork Belly with Preserved Greens|梅菜扣肉|cn||2
Dongpo Pork|东坡肉|cn||2
West Lake Fish in Vinegar|西湖醋鱼|cn|l p|2
Squirrel-Shaped Mandarin Fish|松鼠鳜鱼|cn||3
Beggar's Chicken|叫花鸡|cn|p|3
Longjing Tea Shrimp|龙井虾仁|cn|l h p|3
Pian'erchuan Noodles|片儿川|cn|l|1
Nanjing Salted Duck|盐水鸭|cn|l p|2
Duck Blood Vermicelli Soup|鸭血粉丝汤|cn|l|1
Aozao Noodles|奥灶面|cn|b|1
Sticky Rice Roll|粢饭团|cn|B|1
Guo Bao Rou|锅包肉|cn||2
Pork Stewed with Vermicelli|猪肉炖粉条|cn||1
Copper-Pot Lamb Hot Pot|老北京涮羊肉|cn|l m p|2
Lamb Paomo|羊肉泡馍|cn|m|1
Liangpi Cold Noodles|凉皮|cn|s v|1
Knife-Cut Noodles|刀削面|cn||1
Baozi|包子|cn|b|1
Pot Stickers|锅贴|cn|b|1
Donkey Meat Burger|驴肉火烧|cn|p|1
Xinjiang Pilaf|新疆手抓饭|cn|m|1
Xinjiang Lagman Noodles|新疆拌面|cn|m|1
Roast Lamb Leg|烤羊腿|cn|n m p|3
Guizhou Sour Fish Soup|酸汤鱼|cn|s p|2
Yunnan Mushroom Hot Pot|云南菌子火锅|cn|l h|3
Grilled Cold Noodles|烤冷面|cn|n|1
Oyster Omelette|蚵仔煎|cn|n|1
Taiwanese Popcorn Chicken|盐酥鸡|cn|n|1
Three-Cup Chicken|三杯鸡|cn|p|2
Beef Ball Kway Teow|牛肉丸粿条|cn|l|1
Hot & Sour Shredded Potatoes|酸辣土豆丝|cn|s v g|1
Garlic Broccoli|蒜蓉西兰花|cn|l h v g|1
Home-Style Tofu|家常豆腐|cn||1
Egg Fried Rice|蛋炒饭|cn|n v|1
Garlic Vermicelli Scallops|蒜蓉粉丝蒸扇贝|cn|l p|2
Cola Chicken Wings|可乐鸡翅|cn||1
Braised Prawns|油焖大虾|cn|p|2
Lotus Root & Pork Rib Soup|莲藕排骨汤|cn|l h|1
Old Hen Chicken Soup|老母鸡汤|cn|l h p|2
Wuhan Hot Dry Noodles|热干面|cn|b|1
Spicy Braised Duck Neck|卤鸭脖|cn|s n|1
Tomato Hot Pot|番茄火锅|cn|l|2
Texas Hot Links|德州烟熏香肠|us|p|1
Breakfast Burrito|早餐卷饼|mx|B|1
Bun Bo Hue|顺化牛肉粉|sea|s|1
Broken Rice Plate|越南碎米饭|sea||1
Karaage|日式炸鸡块|jp|n|1
Okonomiyaki|大阪烧|jp|n|2
Bulgogi|韩式烤牛肉|kr|p|2
Samgyetang|参鸡汤|kr|l h p|2
"""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WEB_JSON = os.path.join(HERE, 'dishes.json')
APP_JSON = os.path.join(ROOT, 'apps', 'WhatToEat', 'dishes.json')
TEMPLATE = os.path.join(HERE, 'app.template.html')
INDEX = os.path.join(ROOT, 'index.html')

CUISINES = ('cn', 'us', 'mx', 'jp', 'kr', 'sea', 'west')
TAGS = 'bBnslhvgpm'
# OpenCC s2tw misses these food words; applied after conversion.
TRAD_FIXES = [('面', '麵'), ('幹炒', '乾炒'), ('總彙', '總匯'), ('蝦卷', '蝦捲'), ('子卷', '子捲')]


def to_trad(zh, cc=None):
    if cc is None:
        from opencc import OpenCC
        cc = OpenCC('s2tw')
    t = cc.convert(zh)
    for a, b in TRAD_FIXES:
        t = t.replace(a, b)
    return t


def build():
    """Parse RAW into rows [English, 简体, 繁體, cuisine, tags, price], validating as we go."""
    from opencc import OpenCC
    cc = OpenCC('s2tw')
    out = []
    for line in RAW.strip().splitlines():
        en, zh, cu, tg, pr = [x.strip() for x in line.split('|')]
        tags = tg.replace(' ', '')
        assert set(tags) <= set(TAGS), line
        assert cu in CUISINES, line
        if 'g' in tags: assert 'v' in tags, line
        out.append([en, zh, to_trad(zh, cc), cu, tags, int(pr)])
    ens = [d[0] for d in out]
    assert len(ens) == len(set(ens)), 'dup'
    zs = [d[1] for d in out]; assert len(zs) == len(set(zs)), [z for z in zs if zs.count(z) > 1]
    return out


def to_json(rows):
    return json.dumps(rows, ensure_ascii=False, separators=(',', ':'))


def render_index(rows):
    """The one-page web app (also the Windows app): template with the dish JSON filled in."""
    with open(TEMPLATE, encoding='utf-8') as f:
        return f.read().replace('__DATA__', to_json(rows))


def main():
    out = build()
    print(len(out))
    print(Counter(d[3] for d in out))
    print({t: sum(t in d[4] for d in out) for t in TAGS})
    data = to_json(out)
    open(WEB_JSON, 'w', encoding='utf-8').write(data)
    # Same data for the native app (bundled resource, tracked in git)
    open(APP_JSON, 'w', encoding='utf-8').write(data)
    # The web page / Windows app
    open(INDEX, 'w', encoding='utf-8').write(render_index(out))


if __name__ == '__main__':
    main()

# Dish database. Format: English | 简体 | cuisine | tags
# tags: b=good for breakfast, B=breakfast only, n=late-night, s=spicy,
#       l=light 清淡, h=healthy, v=vegetarian, g=vegan, p=high protein, m=halal-style
RAW = """
Grilled Fish|烤鱼|cn|s n p
Mala Hot Pot|麻辣火锅|cn|s n p
Clear-Broth Hot Pot|清汤火锅|cn|l n p
Chaoshan Beef Hot Pot|潮汕牛肉火锅|cn|l h p
Malatang|麻辣烫|cn|s n
Mapo Tofu|麻婆豆腐|cn|s
Kung Pao Chicken|宫保鸡丁|cn|s p
Boiled Fish in Chili Oil|水煮鱼|cn|s p
Spicy Dry Pot|麻辣干锅|cn|s
Dan Dan Noodles|担担面|cn|s
Chongqing Noodles|重庆小面|cn|s b
Spicy Crawfish|麻辣小龙虾|cn|s n
Hunan Chili Pork|辣椒炒肉|cn|s
Fish Head with Chopped Chili|剁椒鱼头|cn|s p
Twice-Cooked Pork|回锅肉|cn|s
Saliva Chicken|口水鸡|cn|s p
Xiaolongbao|小笼包|cn|b
Shengjian Bao|生煎包|cn|b
Scallion Oil Noodles|葱油拌面|cn|b
Red-Braised Pork|红烧肉|cn|
Sweet & Sour Spare Ribs|糖醋小排|cn|
Wontons|馄饨|cn|b n l
Jianbing|煎饼果子|cn|B
Congee|粥|cn|b n l h
Soy Milk & Youtiao|豆浆油条|cn|B v g
Scallion Pancake|葱油饼|cn|b
Dim Sum|广式早茶|cn|b
Rice Noodle Rolls|肠粉|cn|b l
Char Siu Rice|叉烧饭|cn|
Roast Goose Rice|烧鹅饭|cn|
Clay Pot Rice|煲仔饭|cn|
Wonton Noodles|云吞面|cn|n l
Beef Chow Fun|干炒牛河|cn|n
Peking Duck|北京烤鸭|cn|p
Dumplings|饺子|cn|n
Lanzhou Beef Noodles|兰州牛肉面|cn|b m p
Lamb Skewers|羊肉串|cn|s n m p
Big Plate Chicken|大盘鸡|cn|s m p
Oil-Splashed Noodles|油泼面|cn|s v g
Rou Jia Mo|肉夹馍|cn|
Zha Jiang Mian|炸酱面|cn|
Cumin Lamb|孜然羊肉|cn|s m p
Chinese BBQ Skewers|烧烤撸串|cn|s n
Tomato & Egg Rice|番茄炒蛋饭|cn|l v
Yangzhou Fried Rice|扬州炒饭|cn|n
General Tso's Chicken|左宗棠鸡|cn|
Orange Chicken|橙香鸡|cn|
Beef & Broccoli|西兰花炒牛肉|cn|h p
Luosifen|螺蛳粉|cn|s n
Guilin Rice Noodles|桂林米粉|cn|s
Crossing-the-Bridge Noodles|过桥米线|cn|l
Hainanese Chicken Rice|海南鸡饭|sea|l h p
Braised Beef Noodles|红烧牛肉面|cn|p
Braised Pork Rice|卤肉饭|cn|
Hairy Crab|大闸蟹|cn|l p
Drunken Chicken|醉鸡|cn|l p
Shanghai Pork Chop|上海炸猪排|cn|
Shanghai Fried Noodles|上海粗炒|cn|n
Yellow Croaker Noodles|黄鱼面|cn|l
Steamed Fish|清蒸鱼|cn|l h p
White-Cut Chicken|白切鸡|cn|l h p
Di San Xian|地三鲜|cn|v g
Stir-Fried Greens|清炒时蔬|cn|l h v g
Smashed Cucumber Salad|拍黄瓜|cn|l h v g
Buddha's Delight|罗汉斋|cn|l h v g
Steamed Egg Custard|鸡蛋羹|cn|l h v
Savory Tofu Pudding|咸豆花|cn|B
Buffalo Wings|水牛城辣鸡翅|us|s n p
Texas Brisket|德州烟熏牛胸肉|us|p
Smoked Pork Ribs|烟熏猪肋排|us|p
Pulled Pork Sandwich|手撕猪肉三明治|us|
Texas Chili|德州辣肉酱|us|s p
Cheeseburger|芝士汉堡|us|n
Southern Fried Chicken|美式炸鸡|us|n p
Nashville Hot Chicken|纳什维尔辣炸鸡|us|s
Chicken Tenders|炸鸡柳|us|n
Mac & Cheese|芝士通心粉|us|v
Chicken-Fried Steak|乡村炸牛排|us|
Philly Cheesesteak|费城芝士牛肉三明治|us|
Hot Dog|热狗|us|n
Ribeye Steak|肋眼牛排|us|p
Pancakes|美式松饼|us|B v
Biscuits & Gravy|美式司康配肉汁|us|B
Chicken & Waffles|炸鸡配华夫饼|us|b
Bagel & Lox|三文鱼贝果|us|B
Kolaches|捷克馅饼|us|B
Avocado Toast|牛油果吐司|us|b l h v
Club Sandwich|总汇三明治|us|
Caesar Salad|凯撒沙拉|us|l
Cobb Salad|科布沙拉|us|h p
Grilled Salmon Salad|烤三文鱼沙拉|us|l h p
Grilled Chicken Bowl|烤鸡肉饭碗|us|h p
Veggie Burger|素食汉堡|us|h v
Poke Bowl|夏威夷波奇饭|us|l h p
Clam Chowder|蛤蜊浓汤|us|
Lobster Roll|龙虾卷|us|p
Pepperoni Pizza|意式辣香肠披萨|us|n
Cajun Crawfish Boil|卡津小龙虾|us|s
Gumbo|秋葵浓汤|us|s
Shrimp Po' Boy|炸虾三明治|us|
Shrimp & Grits|鲜虾玉米粥|us|
Fried Catfish|炸鲶鱼|us|
Fajitas|铁板法士达|mx|p
Tacos al Pastor|墨西哥烤肉塔可|mx|n
Birria Tacos|墨西哥炖肉塔可|mx|s n
Breakfast Tacos|早餐塔可|mx|B
Cheese Enchiladas|芝士恩奇拉达|mx|v
Queso & Chips|芝士酱玉米片|mx|n v
Burrito|墨西哥卷饼|mx|n
Bean & Rice Burrito|豆子米饭卷饼|mx|
Cheese Quesadilla|墨西哥芝士薄饼|mx|n v
Burrito Bowl|墨西哥饭碗|mx|h p
Carne Asada|墨西哥烤牛排|mx|p
Tamales|墨西哥粽子|mx|
Tortilla Soup|墨西哥玉米饼汤|mx|l
Tonkotsu Ramen|豚骨拉面|jp|n
Sushi|寿司|jp|l h p
Sashimi|刺身|jp|l h p
Tonkatsu|日式炸猪排|jp|
Udon|乌冬面|jp|l
Japanese Curry Rice|日式咖喱饭|jp|
Gyudon|牛丼|jp|b n
Yakitori|日式烤串|jp|n p
Sukiyaki|寿喜烧|jp|p
Unagi Don|鳗鱼饭|jp|p
Vegetable Tempura|蔬菜天妇罗|jp|v
Onigiri|饭团|jp|b l
Korean BBQ|韩式烤肉|kr|n p
Korean Fried Chicken|韩式炸鸡|kr|n
Bibimbap|石锅拌饭|kr|h
Kimchi Stew|泡菜汤|kr|s
Tteokbokki|辣炒年糕|kr|s n
Army Stew|部队锅|kr|s n
Soft Tofu Stew|嫩豆腐汤|kr|s l
Naengmyeon|韩式冷面|kr|l
Pho|越南河粉|sea|b n l h
Banh Mi|越南法棍三明治|sea|b
Viet-Cajun Crawfish|越式卡津小龙虾|sea|s
Vermicelli Bowl|越南拌米粉|sea|l h
Fresh Spring Rolls|越南鲜春卷|sea|l h
Pad Thai|泰式炒河粉|sea|
Tom Yum Soup|冬阴功汤|sea|s l
Green Curry|泰式绿咖喱|sea|s
Pad Kra Pao|泰式打抛饭|sea|s
Thai Papaya Salad|青木瓜沙拉|sea|s l h
Laksa|叻沙|sea|s
Nasi Lemak|椰浆饭|sea|m
Satay|沙爹串|sea|m p
Spaghetti Bolognese|肉酱意面|west|
Carbonara|培根蛋酱意面|west|
Margherita Pizza|玛格丽特披萨|west|v
Lasagna|意式千层面|west|
Mushroom Risotto|蘑菇烩饭|west|
Pasta Primavera|时蔬意面|west|l v
Fish & Chips|炸鱼薯条|west|
Greek Salad|希腊沙拉|west|l h v
Chicken Shawarma|鸡肉沙威玛|west|m p
Lamb Kebab Plate|烤羊肉卡巴布|west|m p
Falafel Wrap|鹰嘴豆丸子卷|west|h v g
Hummus Plate|鹰嘴豆泥拼盘|west|l h v g
Butter Chicken|印度黄油鸡|west|
Chana Masala|印度咖喱鹰嘴豆|west|s v
Chongqing Spicy Chicken|辣子鸡|cn|s p
Fuqi Feipian|夫妻肺片|cn|s p
Maoxuewang|毛血旺|cn|s
Water-Boiled Beef|水煮牛肉|cn|s p
Fish-Fragrant Shredded Pork|鱼香肉丝|cn|s
Fish-Fragrant Eggplant|鱼香茄子|cn|s
Dry-Fried Green Beans|干煸四季豆|cn|s
Chuan Chuan Xiang|串串香|cn|s n
Pickled-Cabbage Fish|酸菜鱼|cn|s p
Mala Xiang Guo|麻辣香锅|cn|s
Sichuan Cold Noodles|四川凉面|cn|s
Wontons in Chili Oil|红油抄手|cn|s
Zhong Dumplings|钟水饺|cn|s
Spicy Rabbit Head|麻辣兔头|cn|s n
Mao's Red-Braised Pork|毛氏红烧肉|cn|
Changsha Stinky Tofu|长沙臭豆腐|cn|s n
Hunan Rice Noodles|湖南米粉|cn|s b
Cured Pork with Garlic Sprouts|蒜苗炒腊肉|cn|s
Shrimp Dumplings|虾饺|cn|b l
Siu Mai|烧卖|cn|b
Char Siu Bao|叉烧包|cn|b
Egg Tarts|蛋挞|cn|b
Salt & Pepper Shrimp|椒盐虾|cn|p
Crispy Roast Pork|脆皮烧肉|cn|p
Soy Sauce Chicken|豉油鸡|cn|p
Beef Brisket Noodles|牛腩面|cn|p
Cantonese Slow-Cooked Soup|广式老火汤|cn|l h
Steamed Ribs with Black Bean|豉汁蒸排骨|cn|b
Pineapple Bun & Milk Tea|菠萝包配奶茶|cn|B
Baked Pork Chop Rice|焗猪扒饭|cn|
Typhoon Shelter Crab|避风塘炒蟹|cn|s p
Braised Lion's Head Meatballs|红烧狮子头|cn|
Shanghai Smoked Fish|上海熏鱼|cn|
Shanghai Stir-Fried Rice Cakes|上海炒年糕|cn|
Shanghai Vegetable Rice|菜饭|cn|
Pork Belly with Preserved Greens|梅菜扣肉|cn|
Dongpo Pork|东坡肉|cn|
West Lake Fish in Vinegar|西湖醋鱼|cn|l p
Squirrel-Shaped Mandarin Fish|松鼠鳜鱼|cn|
Beggar's Chicken|叫花鸡|cn|p
Longjing Tea Shrimp|龙井虾仁|cn|l h p
Pian'erchuan Noodles|片儿川|cn|l
Nanjing Salted Duck|盐水鸭|cn|l p
Duck Blood Vermicelli Soup|鸭血粉丝汤|cn|l
Aozao Noodles|奥灶面|cn|b
Sticky Rice Roll|粢饭团|cn|B
Guo Bao Rou|锅包肉|cn|
Pork Stewed with Vermicelli|猪肉炖粉条|cn|
Copper-Pot Lamb Hot Pot|老北京涮羊肉|cn|l m p
Lamb Paomo|羊肉泡馍|cn|m
Liangpi Cold Noodles|凉皮|cn|s v
Knife-Cut Noodles|刀削面|cn|
Baozi|包子|cn|b
Pot Stickers|锅贴|cn|b
Donkey Meat Burger|驴肉火烧|cn|p
Xinjiang Pilaf|新疆手抓饭|cn|m
Xinjiang Lagman Noodles|新疆拌面|cn|m
Roast Lamb Leg|烤羊腿|cn|n m p
Guizhou Sour Fish Soup|酸汤鱼|cn|s p
Yunnan Mushroom Hot Pot|云南菌子火锅|cn|l h
Grilled Cold Noodles|烤冷面|cn|n
Oyster Omelette|蚵仔煎|cn|n
Taiwanese Popcorn Chicken|盐酥鸡|cn|n
Three-Cup Chicken|三杯鸡|cn|p
Beef Ball Kway Teow|牛肉丸粿条|cn|l
Hot & Sour Shredded Potatoes|酸辣土豆丝|cn|s v g
Garlic Broccoli|蒜蓉西兰花|cn|l h v g
Home-Style Tofu|家常豆腐|cn|
Egg Fried Rice|蛋炒饭|cn|n v
Garlic Vermicelli Scallops|蒜蓉粉丝蒸扇贝|cn|l p
Cola Chicken Wings|可乐鸡翅|cn|
Braised Prawns|油焖大虾|cn|p
Lotus Root & Pork Rib Soup|莲藕排骨汤|cn|l h
Old Hen Chicken Soup|老母鸡汤|cn|l h p
Wuhan Hot Dry Noodles|热干面|cn|b
Spicy Braised Duck Neck|卤鸭脖|cn|s n
Tomato Hot Pot|番茄火锅|cn|l
Spiced Braised Beef|酱牛肉|cn|p
Beijing Barbecue|北京烤肉|cn|n p
Braised Pork Knuckle|酱肘子|cn|p
Fried Dough Twists|麻花|cn|
Dragon Beard Noodles|龙须面|cn|l
Minjian Noodles|抿尖面|cn|
Cat's Ear Noodles|猫耳朵|cn|
Taigu Cake|太谷饼|cn|b
Mooncake|月饼|cn|
Soy-Braised Pork|酱肉|cn|p
Roast Whole Lamb|烤全羊|cn|m p
Smoked Pork Flatbread|熏肉大饼|cn|p
Sesame Cake|麻饼|cn|
Shaobing|烧饼|cn|b
Zongzi|粽子|cn|b
Buddha Jumps Over the Wall|佛跳墙|cn|p
Dezhou Braised Chicken|德州扒鸡|cn|p
Hu La Tang|胡辣汤|cn|s b
Soup-Filled Buns|灌汤包|cn|b
Zhongning Haozi Noodles|中宁蒿子面|cn|
Hand-Grabbed Mutton|手抓羊肉|cn|m p
Nang Flatbread|馕|cn|b m
Texas Hot Links|德州烟熏香肠|us|p
Breakfast Burrito|早餐卷饼|mx|B
Bun Bo Hue|顺化牛肉粉|sea|s
Broken Rice Plate|越南碎米饭|sea|
Karaage|日式炸鸡块|jp|n
Okonomiyaki|大阪烧|jp|n
Bulgogi|韩式烤牛肉|kr|p
Samgyetang|参鸡汤|kr|l h p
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
    """Parse RAW into rows [English, 简体, 繁體, cuisine, tags], validating as we go."""
    from opencc import OpenCC
    cc = OpenCC('s2tw')
    out = []
    for line in RAW.strip().splitlines():
        en, zh, cu, tg = [x.strip() for x in line.split('|')]
        tags = tg.replace(' ', '')
        assert set(tags) <= set(TAGS), line
        assert cu in CUISINES, line
        if 'g' in tags: assert 'v' in tags, line
        out.append([en, zh, to_trad(zh, cc), cu, tags])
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

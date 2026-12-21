# Dish database. Format: English | 简体 | cuisine | tags
# tags: b=good for breakfast, B=breakfast only, n=late-night, s=spicy,
#       l=light 清淡, h=healthy, v=vegetarian, g=vegan, p=high protein,
#       f=seafood 海鲜 (fish & shellfish, incl. freshwater), k=snack 小吃,
#       d=drink 饮品 (anything without d is food), i=served iced, w=served hot (drinks only)
RAW = """
Grilled Fish|烤鱼|cn|s n p f
Mala Hot Pot|麻辣火锅|cn|s n p
Clear-Broth Hot Pot|清汤火锅|cn|l n p
Chaoshan Beef Hot Pot|潮汕牛肉火锅|cn|l h p
Malatang|麻辣烫|cn|s n
Mapo Tofu|麻婆豆腐|cn|s
Kung Pao Chicken|宫保鸡丁|cn|s p
Boiled Fish in Chili Oil|水煮鱼|cn|s p f
Spicy Dry Pot|麻辣干锅|cn|s
Dan Dan Noodles|担担面|cn|s
Chongqing Noodles|重庆小面|cn|s b
Spicy Crawfish|麻辣小龙虾|cn|s n f
Hunan Chili Pork|辣椒炒肉|cn|s
Fish Head with Chopped Chili|剁椒鱼头|cn|s p f
Twice-Cooked Pork|回锅肉|cn|s
Saliva Chicken|口水鸡|cn|s p
Xiaolongbao|小笼包|cn|b k
Shengjian Bao|生煎包|cn|b k
Scallion Oil Noodles|葱油拌面|cn|b
Red-Braised Pork|红烧肉|cn|
Sweet & Sour Spare Ribs|糖醋小排|cn|
Wontons|馄饨|cn|b n l
Jianbing|煎饼果子|cn|B k
Congee|粥|cn|b n l h
Soy Milk & Youtiao|豆浆油条|cn|B v g k
Scallion Pancake|葱油饼|cn|b k
Dim Sum|广式早茶|cn|b
Rice Noodle Rolls|肠粉|cn|b l k
Char Siu Rice|叉烧饭|cn|
Roast Goose Rice|烧鹅饭|cn|
Clay Pot Rice|煲仔饭|cn|
Wonton Noodles|云吞面|cn|n l
Beef Chow Fun|干炒牛河|cn|n
Peking Duck|北京烤鸭|cn|p
Dumplings|饺子|cn|n
Lanzhou Beef Noodles|兰州牛肉面|cn|b p
Lamb Skewers|羊肉串|cn|s n p
Big Plate Chicken|大盘鸡|cn|s p
Oil-Splashed Noodles|油泼面|cn|s v g
Rou Jia Mo|肉夹馍|cn|k
Zha Jiang Mian|炸酱面|cn|
Cumin Lamb|孜然羊肉|cn|s p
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
Hairy Crab|大闸蟹|cn|l p f
Drunken Chicken|醉鸡|cn|l p
Shanghai Pork Chop|上海炸猪排|cn|
Shanghai Fried Noodles|上海粗炒|cn|n
Yellow Croaker Noodles|黄鱼面|cn|l f
Steamed Fish|清蒸鱼|cn|l h p f
White-Cut Chicken|白切鸡|cn|l h p
Di San Xian|地三鲜|cn|v g
Stir-Fried Greens|清炒时蔬|cn|l h v g
Smashed Cucumber Salad|拍黄瓜|cn|l h v g
Buddha's Delight|罗汉斋|cn|l h v g
Steamed Egg Custard|鸡蛋羹|cn|l h v
Savory Tofu Pudding|咸豆花|cn|B k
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
Hot Dog|热狗|us|n k
Ribeye Steak|肋眼牛排|us|p
Pancakes|美式松饼|us|B v
Biscuits & Gravy|美式司康配肉汁|us|B
Chicken & Waffles|炸鸡配华夫饼|us|b
Bagel & Lox|三文鱼贝果|us|B f
Kolaches|捷克馅饼|us|B k
Avocado Toast|牛油果吐司|us|b l h v
Club Sandwich|总汇三明治|us|
Caesar Salad|凯撒沙拉|us|l
Cobb Salad|科布沙拉|us|h p
Grilled Salmon Salad|烤三文鱼沙拉|us|l h p f
Grilled Chicken Bowl|烤鸡肉饭碗|us|h p
Veggie Burger|素食汉堡|us|h v
Poke Bowl|夏威夷波奇饭|us|l h p f
Clam Chowder|蛤蜊浓汤|us|f
Lobster Roll|龙虾卷|us|p f
Pepperoni Pizza|意式辣香肠披萨|us|n
Cajun Crawfish Boil|卡津小龙虾|us|s f
Gumbo|秋葵浓汤|us|s
Shrimp Po' Boy|炸虾三明治|us|f
Shrimp & Grits|鲜虾玉米粥|us|f
Fried Catfish|炸鲶鱼|us|f
Fajitas|铁板法士达|mx|p
Tacos al Pastor|墨西哥烤肉塔可|mx|n
Birria Tacos|墨西哥炖肉塔可|mx|s n
Breakfast Tacos|早餐塔可|mx|B
Cheese Enchiladas|芝士恩奇拉达|mx|v
Queso & Chips|芝士酱玉米片|mx|n v k
Burrito|墨西哥卷饼|mx|n
Bean & Rice Burrito|豆子米饭卷饼|mx|
Cheese Quesadilla|墨西哥芝士薄饼|mx|n v
Burrito Bowl|墨西哥饭碗|mx|h p
Carne Asada|墨西哥烤牛排|mx|p
Tamales|墨西哥粽子|mx|k
Tortilla Soup|墨西哥玉米饼汤|mx|l
Tonkotsu Ramen|豚骨拉面|jp|n
Sushi|寿司|jp|l h p f
Sashimi|刺身|jp|l h p f
Tonkatsu|日式炸猪排|jp|
Udon|乌冬面|jp|l
Japanese Curry Rice|日式咖喱饭|jp|
Gyudon|牛丼|jp|b n
Yakitori|日式烤串|jp|n p k
Sukiyaki|寿喜烧|jp|p
Unagi Don|鳗鱼饭|jp|p f
Vegetable Tempura|蔬菜天妇罗|jp|v
Onigiri|饭团|jp|b l k
Korean BBQ|韩式烤肉|kr|n p
Korean Fried Chicken|韩式炸鸡|kr|n
Bibimbap|石锅拌饭|kr|h
Kimchi Stew|泡菜汤|kr|s
Tteokbokki|辣炒年糕|kr|s n k
Army Stew|部队锅|kr|s n
Soft Tofu Stew|嫩豆腐汤|kr|s l
Naengmyeon|韩式冷面|kr|l
Pho|越南河粉|sea|b n l h
Banh Mi|越南法棍三明治|sea|b
Viet-Cajun Crawfish|越式卡津小龙虾|sea|s f
Vermicelli Bowl|越南拌米粉|sea|l h
Fresh Spring Rolls|越南鲜春卷|sea|l h k
Pad Thai|泰式炒河粉|sea|
Tom Yum Soup|冬阴功汤|sea|s l f
Green Curry|泰式绿咖喱|sea|s
Pad Kra Pao|泰式打抛饭|sea|s
Thai Papaya Salad|青木瓜沙拉|sea|s l h
Laksa|叻沙|sea|s
Nasi Lemak|椰浆饭|sea|
Satay|沙爹串|sea|p k
Spaghetti Bolognese|肉酱意面|west|
Carbonara|培根蛋酱意面|west|
Margherita Pizza|玛格丽特披萨|west|v
Lasagna|意式千层面|west|
Mushroom Risotto|蘑菇烩饭|west|
Pasta Primavera|时蔬意面|west|l v
Fish & Chips|炸鱼薯条|west|f
Greek Salad|希腊沙拉|west|l h v
Chicken Shawarma|鸡肉沙威玛|west|p
Lamb Kebab Plate|烤羊肉卡巴布|west|p
Falafel Wrap|鹰嘴豆丸子卷|west|h v g k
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
Pickled-Cabbage Fish|酸菜鱼|cn|s p f
Mala Xiang Guo|麻辣香锅|cn|s
Sichuan Cold Noodles|四川凉面|cn|s
Wontons in Chili Oil|红油抄手|cn|s
Zhong Dumplings|钟水饺|cn|s
Spicy Rabbit Head|麻辣兔头|cn|s n
Mao's Red-Braised Pork|毛氏红烧肉|cn|
Changsha Stinky Tofu|长沙臭豆腐|cn|s n k
Hunan Rice Noodles|湖南米粉|cn|s b
Cured Pork with Garlic Sprouts|蒜苗炒腊肉|cn|s
Shrimp Dumplings|虾饺|cn|b l f k
Siu Mai|烧卖|cn|b k
Char Siu Bao|叉烧包|cn|b k
Egg Tarts|蛋挞|cn|b k
Salt & Pepper Shrimp|椒盐虾|cn|p f
Crispy Roast Pork|脆皮烧肉|cn|p
Soy Sauce Chicken|豉油鸡|cn|p
Beef Brisket Noodles|牛腩面|cn|p
Cantonese Slow-Cooked Soup|广式老火汤|cn|l h
Steamed Ribs with Black Bean|豉汁蒸排骨|cn|b
Pineapple Bun & Milk Tea|菠萝包配奶茶|cn|B k
Baked Pork Chop Rice|焗猪扒饭|cn|
Typhoon Shelter Crab|避风塘炒蟹|cn|s p f
Braised Lion's Head Meatballs|红烧狮子头|cn|
Shanghai Smoked Fish|上海熏鱼|cn|f
Shanghai Stir-Fried Rice Cakes|上海炒年糕|cn|
Shanghai Vegetable Rice|菜饭|cn|
Pork Belly with Preserved Greens|梅菜扣肉|cn|
Dongpo Pork|东坡肉|cn|
West Lake Fish in Vinegar|西湖醋鱼|cn|l p f
Squirrel-Shaped Mandarin Fish|松鼠鳜鱼|cn|f
Beggar's Chicken|叫花鸡|cn|p
Longjing Tea Shrimp|龙井虾仁|cn|l h p f
Pian'erchuan Noodles|片儿川|cn|l
Nanjing Salted Duck|盐水鸭|cn|l p
Duck Blood Vermicelli Soup|鸭血粉丝汤|cn|l k
Aozao Noodles|奥灶面|cn|b
Sticky Rice Roll|粢饭团|cn|B k
Guo Bao Rou|锅包肉|cn|
Pork Stewed with Vermicelli|猪肉炖粉条|cn|
Copper-Pot Lamb Hot Pot|老北京涮羊肉|cn|l p
Lamb Paomo|羊肉泡馍|cn|
Liangpi Cold Noodles|凉皮|cn|s v k
Knife-Cut Noodles|刀削面|cn|
Baozi|包子|cn|b k
Pot Stickers|锅贴|cn|b k
Donkey Meat Burger|驴肉火烧|cn|p k
Xinjiang Pilaf|新疆手抓饭|cn|
Xinjiang Lagman Noodles|新疆拌面|cn|
Roast Lamb Leg|烤羊腿|cn|n p
Guizhou Sour Fish Soup|酸汤鱼|cn|s p f
Yunnan Mushroom Hot Pot|云南菌子火锅|cn|l h
Grilled Cold Noodles|烤冷面|cn|n k
Oyster Omelette|蚵仔煎|cn|n f k
Taiwanese Popcorn Chicken|盐酥鸡|cn|n k
Three-Cup Chicken|三杯鸡|cn|p
Beef Ball Kway Teow|牛肉丸粿条|cn|l
Hot & Sour Shredded Potatoes|酸辣土豆丝|cn|s v g
Garlic Broccoli|蒜蓉西兰花|cn|l h v g
Home-Style Tofu|家常豆腐|cn|
Egg Fried Rice|蛋炒饭|cn|n v
Garlic Vermicelli Scallops|蒜蓉粉丝蒸扇贝|cn|l p f
Cola Chicken Wings|可乐鸡翅|cn|
Braised Prawns|油焖大虾|cn|p f
Lotus Root & Pork Rib Soup|莲藕排骨汤|cn|l h
Old Hen Chicken Soup|老母鸡汤|cn|l h p
Wuhan Hot Dry Noodles|热干面|cn|b
Spicy Braised Duck Neck|卤鸭脖|cn|s n k
Tomato Hot Pot|番茄火锅|cn|l
Spiced Braised Beef|酱牛肉|cn|p
Griddle Barbecue|炙子烤肉|cn|n p
Braised Pork Knuckle|酱肘子|cn|p
Fried Dough Twists|麻花|cn|k
Dragon Beard Noodles|龙须面|cn|l
Minjian Noodles|抿尖面|cn|
Cat's Ear Noodles|猫耳朵|cn|
Taigu Cake|太谷饼|cn|b k
Mooncake|月饼|cn|k
Soy-Braised Pork|酱肉|cn|p
Roast Whole Lamb|烤全羊|cn|p
Smoked Pork Flatbread|熏肉大饼|cn|p k
Sesame Cake|麻饼|cn|k
Shaobing|烧饼|cn|b k
Zongzi|粽子|cn|b k
Buddha Jumps Over the Wall|佛跳墙|cn|p
Braised Whole Chicken|扒鸡|cn|p
Hu La Tang|胡辣汤|cn|s b
Soup-Filled Buns|灌汤包|cn|b k
Haozi Noodles|蒿子面|cn|
Hand-Grabbed Mutton|手抓羊肉|cn|p
Nang Flatbread|馕|cn|b k
Texas Hot Links|德州烟熏香肠|us|p
Breakfast Burrito|早餐卷饼|mx|B
Bun Bo Hue|顺化牛肉粉|sea|s
Broken Rice Plate|越南碎米饭|sea|
Karaage|日式炸鸡块|jp|n k
Okonomiyaki|大阪烧|jp|n
Bulgogi|韩式烤牛肉|kr|p
Samgyetang|参鸡汤|kr|l h p
Yan Du Xian (Bamboo Shoot & Pork Soup)|腌笃鲜|cn|l
Shanghai Oil-Fried River Shrimp|油爆虾|cn|p f
Braised Kao Fu (Wheat Gluten)|四喜烤麸|cn|v g
Braised Pork Intestines with Clover Sprouts|草头圈子|cn|
Pork Chop with Rice Cakes|排骨年糕|cn|
Eight-Treasure Spicy Sauce|八宝辣酱|cn|s
Sizzling Eel Shreds|响油鳝丝|cn|p f
Crab-Shell Sesame Pastry|蟹壳黄|cn|b k
Fresh Pork Mooncake|鲜肉月饼|cn|b k
Shanghai Borscht|罗宋汤|cn|
Luzhu Huoshao (Beijing Offal Stew)|卤煮火烧|cn|n
Beijing Quick-Boiled Tripe|爆肚|cn|p
Chao Gan (Stewed Liver & Intestines)|炒肝|cn|b
Shredded Pork in Beijing Sauce|京酱肉丝|cn|
Douzhi & Jiaoquan|豆汁焦圈|cn|B v g k
Door-Nail Beef Pie|门钉肉饼|cn|k
Candied Hawthorn Skewers|糖葫芦|cn|v g k
Rolling Donkey (Sticky Rice Roll)|驴打滚|cn|v g k
Guobacai (Tianjin Pancake Strips in Gravy)|锅巴菜|cn|B k
Tianjin Fried Rice Cake|炸糕|cn|b v g k
Tianjin Pork Buns|天津包子|cn|b k
Lao Bao San (Tianjin Pork Trio Stir-Fry)|老爆三|cn|
Tianjin Crispy Carp|罾蹦鲤鱼|cn|p f
Sampan Congee|艇仔粥|cn|b n
Jidi Congee (Pork Offal Congee)|及第粥|cn|b
Century Egg & Pork Congee|皮蛋瘦肉粥|cn|b n l
Baiyun Pork Trotters|白云猪手|cn|
Sizzling Chicken Claypot|啫啫鸡煲|cn|p
Double-Skin Milk Pudding|双皮奶|cn|v k
Cantonese Beef Offal Stew|牛杂|cn|n k
Curry Fish Balls|咖喱鱼蛋|cn|s n f k
Cart Noodles|车仔面|cn|n k
Hong Kong French Toast|西多士|cn|b v k
Egg Waffles|鸡蛋仔|cn|v k
Luncheon Meat & Egg Noodles|餐蛋面|cn|B
Imitation Shark Fin Soup|碗仔翅|cn|n k
Zha Leung (Rice Roll with Youtiao)|炸两|cn|b k
Steamed Chicken Feet|凤爪|cn|b k
Lo Mai Gai (Sticky Rice in Lotus Leaf)|糯米鸡|cn|b k
Turnip Cake|萝卜糕|cn|b k
Custard Lava Bun|流沙包|cn|b v k
Chaoshan Braised Goose|潮汕卤鹅|cn|p
Hakka Stuffed Tofu|客家酿豆腐|cn|
Hakka Salt-Baked Chicken|盐焗鸡|cn|p
Longjiang Pork Knuckle Rice|隆江猪脚饭|cn|
Chaoshan Seafood Claypot Congee|潮汕砂锅粥|cn|n l f
Stir-Fried Spinach|清炒菠菜|cn|l h v g
Spicy Stir-Fried Cabbage|炝炒卷心菜|cn|s v g
Dry-Pot Cauliflower|干锅花菜|cn|s
Lettuce in Oyster Sauce|蚝油生菜|cn|l h
Blanched Choy Sum|白灼菜心|cn|l h v g
Garlic Water Spinach|蒜蓉空心菜|cn|l h v g
Vinegar-Glazed Napa Cabbage|醋溜白菜|cn|l v g
Bok Choy with Shiitake|香菇油菜|cn|l h v g
Stir-Fried Snow Peas|清炒荷兰豆|cn|l h v g
Stir-Fried Pea Shoots|清炒豆苗|cn|l h v g
Braised Eggplant|红烧茄子|cn|v g
Braised Spring Bamboo Shoots|油焖笋|cn|v g
Wood Ear Mushroom Salad|凉拌木耳|cn|l h v g
Celery & Lily Bulb Stir-Fry|西芹百合|cn|l h v g
Kelp Salad|凉拌海带丝|cn|l h v g
Stir-Fried Luffa|清炒丝瓜|cn|l h v g
Garlic Amaranth Greens|蒜蓉苋菜|cn|l h v g
Stir-Fried Lotus Root|清炒藕片|cn|l h v g
Blistered Green Peppers|虎皮青椒|cn|s v g
Gai Lan with Ginger|姜汁芥兰|cn|l h v g
Stir-Fried Baby Bok Choy (Jimaocai)|清炒鸡毛菜|cn|l h v g
Malantou with Pressed Tofu|马兰头拌香干|cn|l h v g
Qiang Bing (Thick Scallion Flatbread)|羌饼|cn|b k
Egg-Filled Pancake|鸡蛋灌饼|cn|b v k
Hand-Pulled Flatbread|手抓饼|cn|b k
Pork Buns|鲜肉包|cn|b k
Vegetable Buns|菜包|cn|b v k
Red Bean Buns|豆沙包|cn|b v g k
Custard Buns|奶黄包|cn|b v k
Chive Pockets|韭菜盒子|cn|b v k
Radish Fritters|油墩子|cn|b k
Fried Sticky Rice Cake|粢饭糕|cn|B v g k
Roasted Sweet Potato|烤红薯|cn|h v g k
Hot & Sour Sweet Potato Noodles|酸辣粉|cn|s n k
Crab-Stuffed Orange|蟹酿橙|cn|l p f
Crab Roe & Fat Rice (Tu Huang You)|秃黄油拌饭|cn|f
Crab Roe Noodles|蟹黄拌面|cn|f
Crab Xiaolongbao|蟹粉小笼|cn|b f k
Crab Roe Tofu|蟹粉豆腐|cn|f
Crab Meat Lion's Head|蟹粉狮子头|cn|f
Drunken Crab|醉蟹|cn|f
Shanghai Batter-Fried Crab|面拖蟹|cn|f
Steamed Swimming Crab|清蒸梭子蟹|cn|l h p f
Swimming Crab with Rice Cakes|年糕炒梭子蟹|cn|f
Spicy Crab|香辣蟹|cn|s n f
Ginger-Scallion Mud Crab|姜葱炒肉蟹|cn|p f
Poached Greasyback Shrimp|白灼基围虾|cn|l h p f
Salt & Pepper Mantis Shrimp|椒盐皮皮虾|cn|n f
Steamed Grouper|清蒸石斑鱼|cn|l h p f
Braised Hairtail|红烧带鱼|cn|p f
Yellow Croaker & Pickled Greens Soup|雪菜大汤黄鱼|cn|l p f
Crucian Carp & Radish Soup|萝卜丝鲫鱼汤|cn|l h f
Garlic Grilled Oysters|蒜蓉烤生蚝|cn|n p f
Steamed Abalone with Garlic|蒜蓉蒸鲍鱼|cn|p f
Razor Clams with Scallion Oil|葱油蛏子|cn|l f
Spicy Stir-Fried Clams|辣炒花蛤|cn|s n f
Teppan Squid|铁板鱿鱼|cn|n f k
Lobster in Superior Stock|上汤焗龙虾|cn|p f
Braised Sea Cucumber with Scallion|葱烧海参|cn|p f
Arctic Surf Clam Sashimi|刺身北极贝|jp|l h p f
Salmon Sashimi|三文鱼刺身|jp|l h p f
Sweet Shrimp Sashimi|甜虾刺身|jp|l h p f
Chicken Stewed with Mushrooms|小鸡炖蘑菇|cn|p
Sauerkraut & Pork Belly Stew|酸菜白肉|cn|
Crispy Pork Strips in Sauce|溜肉段|cn|
Northeastern Mixed Stew|东北乱炖|cn|
Green Pepper & Dried Tofu|尖椒干豆腐|cn|s v g
Braised Pork Spine|酱骨架|cn|p
Pig-Slaughter Stew|杀猪菜|cn|
Iron-Pot Stewed Goose|铁锅炖大鹅|cn|p
Northeastern Mung Bean Sheet Salad|东北大拉皮|cn|l
Pine Nut & Corn Stir-Fry|松仁玉米|cn|v
Stir-Fried Pork Liver|熘肝尖|cn|
Pork Skin Jelly|皮冻|cn|
Candied Sweet Potato|拔丝地瓜|cn|v g k
Snow-Coated Red Bean Fritters|雪衣豆沙|cn|v k
Sticky Bean Buns|黏豆包|cn|b v g k
Harbin Red Sausage|哈尔滨红肠|cn|k
Shenyang Chicken Rack|沈阳鸡架|cn|n k
Demoli Fish Stew|得莫利炖鱼|cn|p f
Raw Vegetables with Dipping Sauce|蘸酱菜|cn|l h v
Taro Boba Milk Tea|芋泥波波奶茶|cn|d v i w
Pudding Milk Tea|布丁奶茶|cn|d i w
Coconut Jelly Milk Tea|椰果奶茶|cn|d v i w
Red Bean Milk Tea|红豆奶茶|cn|d v i w
Grass Jelly Milk Tea|仙草奶茶|cn|d v i w
Three-Topping Milk Tea|三兄弟奶茶|cn|d i w
Jasmine Milk Tea|茉莉奶绿|cn|d v i w
Osmanthus Oolong Milk Tea|桂花乌龙奶茶|cn|d v i w
Tieguanyin Milk Tea|铁观音奶茶|cn|d v i w
Black Tea Latte|红茶拿铁|cn|d v i w
Grape Fruit Tea with Cheese Foam|芝士葡萄果茶|cn|d v i
Strawberry Fruit Tea with Cheese Foam|芝士草莓果茶|cn|d v i
Hand-Pounded Lemon Tea|手打柠檬茶|cn|d l v g i
Yashixiang Lemon Tea|鸭屎香柠檬茶|cn|d l v g i
Fresh Lemon Water|冰鲜柠檬水|cn|d l v g i
Passion Fruit Tea|百香果茶|cn|d l v g i
Grapefruit Fruit Tea|西柚果茶|cn|d l v g i
Fresh Watermelon Juice|鲜榨西瓜汁|cn|d l h v g i
Mango Slush|芒果冰沙|cn|d v g i
Strawberry Fresh Milk|草莓鲜奶|cn|d v i
Winter Melon Tea|冬瓜茶|cn|d l v g i
Bubble Milk Tea|珍珠奶茶|cn|d v n i w
Brown Sugar Boba Milk|黑糖珍珠鲜奶|cn|d v i w
Cheese Foam Tea|芝士奶盖茶|cn|d v i
Fresh Fruit Tea|鲜果茶|cn|d l v g i
Hong Kong Milk Tea|港式奶茶|cn|d v b i w
Yuenyeung Coffee Tea|港式鸳鸯|cn|d v b i w
Iced Lemon Tea|港式冻柠茶|cn|d l v g i
Soy Milk|豆浆|cn|d b l h v g i w
Sour Plum Drink|酸梅汤|cn|d l v g n i
Herbal Tea|凉茶|cn|d l h v g i w
Chrysanthemum Tea|菊花茶|cn|d l h v g i w
Longjing Green Tea|龙井茶|cn|d l h v g w
Oolong Tea|乌龙茶|cn|d l h v g i w
Pu-erh Tea|普洱茶|cn|d l h v g w
Coconut Latte|生椰拿铁|cn|d v g b i w
Walnut Drink|核桃露|cn|d v g b i w
Grass Jelly Drink|烧仙草|cn|d v i w
Mango Pomelo Sago|杨枝甘露|cn|d v i
Beibingyang Orange Soda|北冰洋汽水|cn|d v g i
Americano|美式咖啡|us|d v g b i w
Cold Brew|冷萃咖啡|us|d v g b i
Milkshake|奶昔|us|d v n i
Lemonade|柠檬水|us|d l v g i
Southern Sweet Tea|南方甜茶|us|d v g i
Fruit Smoothie|水果冰沙|us|d h v i
Hot Chocolate|热巧克力|us|d v n w
Root Beer Float|沙士冰淇淋|us|d v i
Horchata|墨西哥米浆|mx|d v i
Agua Fresca|墨西哥鲜果水|mx|d l v g i
Matcha Latte|抹茶拿铁|jp|d v i w
Ramune Soda|弹珠汽水|jp|d v g i
Banana Milk|香蕉牛奶|kr|d v b i
Sikhye|韩式甜米露|kr|d v g i
Dalgona Coffee|韩式泡沫咖啡|kr|d v i
Thai Iced Tea|泰式奶茶|sea|d v i
Vietnamese Iced Coffee|越南冰咖啡|sea|d v b i w
Coconut Water|椰子水|sea|d l h v g i
Teh Tarik|拉茶|sea|d v i w
Sugarcane Juice|甘蔗汁|sea|d l v g i
Latte|拿铁|west|d v b i w
Cappuccino|卡布奇诺|west|d v b w
Espresso|意式浓缩咖啡|west|d v g b w
Fresh Orange Juice|鲜榨橙汁|west|d h v g b i
Cold-Pressed Green Juice|冷压蔬果汁|west|d l h v g i
Kombucha|康普茶|west|d h v g i
Mango Lassi|芒果拉西|west|d v i
Masala Chai|印度香料奶茶|west|d v w
Flat White|澳白|west|d v b i w
Cortado|可塔朵|west|d v b w
Caramel Macchiato|焦糖玛奇朵|us|d v b i w
Cafe Mocha|摩卡|us|d v i w
White Chocolate Mocha|白巧克力摩卡|us|d v i w
Peppermint Mocha|薄荷摩卡|us|d v w
Vanilla Latte|香草拿铁|us|d v b i w
Hazelnut Latte|榛果拿铁|us|d v b i w
Caramel Latte|焦糖拿铁|us|d v i w
Pumpkin Spice Latte|南瓜拿铁|us|d v w
Chestnut Latte|栗子拿铁|cn|d v w
Oat Milk Latte|燕麦拿铁|west|d v g b i w
Brown Sugar Oat Milk Shaken Espresso|黑糖燕麦摇摇冻|us|d v g i
Cafe au Lait|欧蕾咖啡|west|d v b w
Drip Coffee|滴滤咖啡|us|d v g b w
Pour-Over Coffee|手冲咖啡|jp|d v g b i w
Nitro Cold Brew|氮气冷萃|us|d v g i
Vanilla Sweet Cream Cold Brew|香草甜奶油冷萃|us|d v i
Coconut Cold Brew|椰子冷萃|cn|d v g i
Orange Americano|橙汁美式|cn|d v g i
Coconut Cloud Latte|椰云拿铁|cn|d v g i
Velvet Latte|丝绒拿铁|cn|d v i w
Thick Milk Latte|厚乳拿铁|cn|d v i w
Fresh Cheese Latte|生酪拿铁|cn|d v i w
Ice Bock Latte|冰博克拿铁|cn|d v i
Dirty Coffee|脏脏咖啡|cn|d v i
Osmanthus Latte|桂花拿铁|cn|d v i w
Jasmine Latte|茉莉拿铁|cn|d v i w
Rose Latte|玫瑰拿铁|cn|d v i w
Honey Oat Latte|蜂蜜燕麦拿铁|west|d v i w
Mocha Frappe|摩卡冰沙|us|d v i
Caramel Frappe|焦糖咖啡冰沙|us|d v i
Matcha Frappe|抹茶冰沙|jp|d v i
London Fog|伦敦雾伯爵茶拿铁|west|d v w
Chai Latte|香料茶拿铁|west|d v i w
Hojicha Latte|焙茶拿铁|jp|d v i w
Strawberry Acai Refresher|草莓巴西莓清爽饮|us|d l v g i
Mango Dragonfruit Refresher|芒果火龙果清爽饮|us|d l v g i
Pink Drink|粉红饮|us|d v g i
Iced Black Tea|冰红茶|us|d l v g i
Arnold Palmer|半茶半柠檬水|us|d l v g i
White Peach Oolong Tea|白桃乌龙茶|cn|d l v g i w
Earl Grey Tea|伯爵红茶|west|d l v g w
Vanilla Steamed Milk|香草热牛奶|us|d v w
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
TAGS = 'bBnslhvgpfkdiw'
# OpenCC s2tw misses these food words; applied after conversion.
TRAD_FIXES = [('面', '麵'), ('幹炒', '乾炒'), ('總彙', '總匯'), ('蝦卷', '蝦捲'), ('子卷', '子捲'), ('姜蔥', '薑蔥'), ('幹豆腐', '乾豆腐'), ('手衝', '手沖')]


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

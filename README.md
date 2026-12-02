# 吃什么 · What to Eat

A one-page iPhone web app that picks a dish for you, then opens the right map or delivery app for where you are.

- **247 dishes** at dish level (烤鱼, Buffalo Wings, 小笼包, Brisket…) in English, 简体 and 繁體
- **Location-aware**: GPS picks your region and language (US, China, Hong Kong, Taiwan, Japan, Korea, UK, Canada, Australia, plus a default for anywhere else); falls back to time zone
- **Dine-in / Delivery** buttons: Google Maps, Apple Maps, Yelp, DoorDash, Uber Eats in the US; 大众点评, 高德, 美团, 饿了么 in China; and local apps elsewhere
- **Filters**: meal, spice, cuisine, diet (light, healthy, vegetarian, vegan, high protein, halal-style), price
- Re-roll, no repeats of your last 6 picks, hide dishes, add your own, edit tags, history. Everything is saved on your phone.

## Use it on iPhone
1. Open the GitHub Pages link in Safari.
2. Share → **Add to Home Screen**.
3. Allow location when asked.

## Edit the dish list
Dishes live in `tools/dishes.py`. After editing, rebuild `index.html`:

```
pip install opencc-python-reimplemented
cd tools && python3 dishes.py
python3 -c "s=open('app.template.html').read().replace('__DATA__',open('dishes.json').read());open('../index.html','w').write(s)"
```

Diet tags are a best guess; recipes vary by restaurant.

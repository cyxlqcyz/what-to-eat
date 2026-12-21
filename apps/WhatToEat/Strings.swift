import Foundation

/// UI text in English, 简体 and 繁體 (same wording as the web app).
struct Strings {
    let d: [String: String]
    let cu: [String: String]
    let tg: [String: String]

    subscript(_ k: String) -> String { d[k] ?? k }

    static func of(_ l: Lang) -> Strings {
        switch l {
        case .en: return en
        case .zhs: return zhs
        case .zht: return zht
        }
    }

    static let en = Strings(d: [
        "pick": "Pick for me", "again": "Not this", "copy": "Copy name", "edit": "Edit tags", "hide": "Never show",
        "dine": "Dine-in", "deliv": "Delivery", "find": "Where to get it", "pickFirst": "Pick a dish first.",
        "searches": "Searches “%s”", "copies": "Copies “%s” — paste in search", "filters": "Filters", "meal": "Meal",
        "kind": "Type", "both": "Both", "food": "Food only", "drink": "Drinks only",
        "temp": "Iced or hot (drinks)", "iced": "Iced", "hotD": "Hot",
        "any": "Any", "bfast": "Breakfast", "main": "Lunch & dinner", "late": "Late-night", "spice": "Spice",
        "hot": "Spicy", "mild": "Not spicy", "cui": "Cuisine", "diet": "Food", "reset": "Reset filters",
        "match": "%n dishes match", "none": "Nothing matches", "noneSub": "Loosen a filter or reset them.",
        "mine": "My dishes", "add": "Add a dish", "hidden": "Hidden dishes", "unhide": "Show again", "hist": "Recent picks",
        "ready": "Tap the button — your dish prints here", "readySub": "Your filters are remembered.",
        "loc": "Location", "gps": "Use my current location", "locating": "Locating…", "vGps": "GPS", "vTz": "time zone",
        "vMan": "set by you", "auto": "Auto", "locSel": "Or choose a place", "done": "Done",
        "locFail": "Location unavailable — using time zone", "edAdd": "Add a dish", "edEdit": "Edit dish",
        "en": "English name", "zh": "Chinese name 中文名", "cuS": "Cuisine", "tagsL": "Tags",
        "save": "Save", "cancel": "Cancel", "del": "Delete", "copied": "Copied", "empty": "Nothing here yet.",
        "note": "Diet tags are a best guess — recipes vary by restaurant. Filters and your dishes are saved on this device.",
        "hiddenT": "Hidden. Undo under Hidden dishes.", "nameReq": "Enter at least one name.",
    ], cu: ["cn": "Chinese", "us": "American", "mx": "Tex-Mex", "jp": "Japanese", "kr": "Korean", "sea": "SE Asian", "west": "Western & other"],
       tg: ["s": "Spicy", "l": "Light", "h": "Healthy", "v": "Vegetarian", "g": "Vegan", "p": "High protein", "f": "Seafood", "k": "Snack", "d": "Drink", "i": "Iced", "w": "Hot", "b": "Breakfast", "n": "Late-night"])

    static let zhs = Strings(d: [
        "pick": "帮我选", "again": "换一个", "copy": "复制菜名", "edit": "改标签", "hide": "不再推荐",
        "dine": "堂食", "deliv": "外卖", "find": "去哪吃", "pickFirst": "先选一道菜。",
        "searches": "搜索“%s”", "copies": "已复制“%s”，粘贴到搜索", "filters": "筛选", "meal": "餐段",
        "kind": "类型", "both": "都要", "food": "只要吃的", "drink": "只要喝的",
        "temp": "冷热（饮品）", "iced": "冰的", "hotD": "热的",
        "any": "不限", "bfast": "早餐", "main": "正餐", "late": "宵夜", "spice": "辣度",
        "hot": "要辣", "mild": "不辣", "cui": "菜系", "diet": "食物", "reset": "重置筛选",
        "match": "符合 %n 道", "none": "没有符合的菜", "noneSub": "放宽或重置筛选条件。",
        "mine": "我的菜", "add": "添加菜品", "hidden": "已隐藏", "unhide": "恢复", "hist": "最近选过",
        "ready": "点按钮，今天吃什么就印在这里", "readySub": "筛选会自动记住。",
        "loc": "位置", "gps": "使用当前位置", "locating": "定位中…", "vGps": "GPS", "vTz": "按时区",
        "vMan": "手动", "auto": "自动", "locSel": "或选择地点", "done": "完成",
        "locFail": "无法定位，按时区判断", "edAdd": "添加菜品", "edEdit": "编辑菜品",
        "en": "英文名 English name", "zh": "中文名", "cuS": "菜系", "tagsL": "标签",
        "save": "保存", "cancel": "取消", "del": "删除", "copied": "已复制", "empty": "暂无。",
        "note": "饮食标签仅供参考，各店做法不同。筛选和你的菜保存在本机。",
        "hiddenT": "已隐藏，可在“已隐藏”中恢复。", "nameReq": "请至少填写一个名称。",
    ], cu: ["cn": "中餐", "us": "美式", "mx": "墨西哥", "jp": "日料", "kr": "韩餐", "sea": "东南亚", "west": "西餐及其他"],
       tg: ["s": "辣", "l": "清淡", "h": "健康", "v": "素食", "g": "纯素", "p": "高蛋白", "f": "海鲜", "k": "小吃", "d": "饮品", "i": "冰", "w": "热", "b": "早餐", "n": "宵夜"])

    static let zht = Strings(d: [
        "pick": "幫我選", "again": "換一個", "copy": "複製菜名", "edit": "改標籤", "hide": "不再推薦",
        "dine": "堂食", "deliv": "外賣", "find": "去哪吃", "pickFirst": "先選一道菜。",
        "searches": "搜尋「%s」", "copies": "已複製「%s」，貼到搜尋", "filters": "篩選", "meal": "餐段",
        "kind": "類型", "both": "都要", "food": "只要吃的", "drink": "只要喝的",
        "temp": "冷熱（飲品）", "iced": "冰的", "hotD": "熱的",
        "any": "不限", "bfast": "早餐", "main": "正餐", "late": "宵夜", "spice": "辣度",
        "hot": "要辣", "mild": "不辣", "cui": "菜系", "diet": "食物", "reset": "重置篩選",
        "match": "符合 %n 道", "none": "沒有符合的菜", "noneSub": "放寬或重置篩選條件。",
        "mine": "我的菜", "add": "新增菜品", "hidden": "已隱藏", "unhide": "恢復", "hist": "最近選過",
        "ready": "按一下，今天吃什麼就印在這裡", "readySub": "篩選會自動記住。",
        "loc": "位置", "gps": "使用目前位置", "locating": "定位中…", "vGps": "GPS", "vTz": "按時區",
        "vMan": "手動", "auto": "自動", "locSel": "或選擇地點", "done": "完成",
        "locFail": "無法定位，按時區判斷", "edAdd": "新增菜品", "edEdit": "編輯菜品",
        "en": "英文名 English name", "zh": "中文名", "cuS": "菜系", "tagsL": "標籤",
        "save": "儲存", "cancel": "取消", "del": "刪除", "copied": "已複製", "empty": "暫無。",
        "note": "飲食標籤僅供參考，各店做法不同。篩選和你的菜儲存在本機。",
        "hiddenT": "已隱藏，可在「已隱藏」中恢復。", "nameReq": "請至少填寫一個名稱。",
    ], cu: ["cn": "中餐", "us": "美式", "mx": "墨西哥", "jp": "日料", "kr": "韓餐", "sea": "東南亞", "west": "西餐及其他"],
       tg: ["s": "辣", "l": "清淡", "h": "健康", "v": "素食", "g": "純素", "p": "高蛋白", "f": "海鮮", "k": "小吃", "d": "飲品", "i": "冰", "w": "熱", "b": "早餐", "n": "宵夜"])
}

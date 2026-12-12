foods = [
    {"store": "吃得巧海苔飯卷", "name": "雞腿沙拉飯卷", "price": 75, "type": "台式"},
    {"store": "吃得巧海苔飯卷", "name": "雞腿肉鬆飯卷", "price": 80, "type": "台式"},
    {"store": "吃得巧海苔飯卷", "name": "泡菜雞腿飯卷", "price": 80, "type": "台式"},
    {"store": "吃得巧海苔飯卷", "name": "洋蔥牛肉飯卷", "price": 95, "type": "台式"},
    {"store": "吃得巧海苔飯卷", "name": "黑胡椒燒肉飯卷", "price": 80, "type": "台式"},
    {"store": "點醬手作廚房", "name": "油雞腿餐盒", "price": 118, "type": "台式"},
    {"store": "點醬手作廚房", "name": "日式叉燒餐盒", "price": 118, "type": "日式"},
    {"store": "點醬手作廚房", "name": "嘉義涼麵", "price": 78, "type": "台式"},
    {"store": "點醬手作廚房", "name": "日式叉燒飯", "price": 83, "type": "日式"},
    {"store": "點醬手作廚房", "name": "油雞肉飯", "price": 83, "type": "台式"},
    {"store": "鼎拾八平價鍋物", "name": "拾八原味鍋", "price": 170, "type": "火鍋"},
    {"store": "鼎拾八平價鍋物", "name": "歐爸泡菜鍋", "price": 180, "type": "火鍋"},
    {"store": "鼎拾八平價鍋物", "name": "大腸臭臭鍋", "price": 190, "type": "火鍋"},
    {"store": "鼎拾八平價鍋物", "name": "北海道牛奶鍋", "price": 200, "type": "火鍋"},
    {"store": "鼎拾八平價鍋物", "name": "川味麻辣鍋", "price": 200, "type": "火鍋"},
    {"store": "米雅屋蓋飯", "name": "梅干雞腿飯", "price": 150, "type": "蓋飯"},
    {"store": "米雅屋蓋飯", "name": "梅干封肉飯", "price": 180, "type": "蓋飯"},
    {"store": "米雅屋蓋飯", "name": "雞肉醬飯", "price": 180, "type": "蓋飯"},
    {"store": "米雅屋蓋飯", "name": "手切豬肉醬飯", "price": 180, "type": "蓋飯"},
    {"store": "米雅屋蓋飯", "name": "上選肋排飯", "price": 150, "type": "蓋飯"},
    {"store": "麵匡匡", "name": "極濃豚骨拉麵", "price": 220, "type": "日式"},
    {"store": "麵匡匡", "name": "雞白湯拉麵", "price": 215, "type": "日式"},
    {"store": "麵匡匡", "name": "起司牛奶拉麵", "price": 210, "type": "日式"},
    {"store": "麵匡匡", "name": "麻辣拉麵", "price": 225, "type": "日式"},
    {"store": "麵匡匡", "name": "鹹蛋黃拉麵", "price": 215, "type": "日式"},
]
import random
# 輸入預算
def get_budget():
    while True:
        budget = input("請輸入最高餐費預算：").strip()

        if budget.isdecimal():
            return int(budget)
        else:
            print("請輸入非負整數！")
# 選擇料理類型
def get_category():
    categories = ["台式", "日式", "火鍋", "蓋飯", "不限"]

    while True:
        category = input("請選擇料理類型（台式/日式/火鍋/蓋飯/不限）：").strip()

        if category in categories:
            return category
        else:
            print("料理類型不存在，請重新輸入！")
# 篩選符合條件的餐點
def filter_foods(foods, budget, category):
    results = []

    for food in foods:
        if food["price"] <= budget and (food["type"] == category or category == "不限"):
            results.append(food)

    return results
# 顯示篩選結果
def show_results(results):
    if len(results) == 0:
        print("沒有符合條件的餐點")
    else:
        print("共有", len(results), "筆符合條件的餐點")

        for food in results:
            print(food["store"], food["name"], food["price"], "元")
# 隨機推薦餐點
def recommend_food(results):
    if len(results) > 0:
        choice = random.choice(results)
        print("今日推薦：")
        print(choice["store"], choice["name"], choice["price"], "元")
# 主程式
budget = get_budget()
category = get_category()
results = filter_foods(foods, budget, category)

show_results(results)
recommend_food(results)

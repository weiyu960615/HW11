# -*- coding: utf-8 -*-
# 作業編號：HW11
# 姓名：陳薇予
# 學號：D1483966

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 原始資料與固定公式
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]
print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)

# 測試一與測試二依序執行
test_cases = [
    ("測試一", 3),
    ("測試二", 4),
]

for test_name, current_max_sends in test_cases:
    MAX_SENDS = current_max_sends
    print("=" * 50)
    print("學號", student_id, test_name, "預算", BUDGET, "人數上限", MAX_SENDS)

    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0

    while i < len(candidates):
        if len(sent_ids) >= MAX_SENDS:
            break

        person = candidates[i]
        pid = person["id"]
        cost = person["cost"]
        unsub = person["unsubscribed"]
        i += 1
        checked += 1

        if pid in sent_ids:
            status = "重複"
            print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
            continue

        if unsub:
            status = "已退訂"
            print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
            continue

        if cost > remaining:
            status = "預算不足"
            print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
            continue

        status = "已發送"
        remaining -= cost
        sent_ids.append(pid)
        print(pid, status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

    total_spent = BUDGET - remaining
    unchecked = len(candidates) - checked
    print("成功 ID 清單:", sent_ids)
    print("總花費:", total_spent, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)

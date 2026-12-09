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
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)

# 測試一與測試二依序執行
test_cases = [
    ("測試一", 2),
    ("測試二", 3),
]

for test_name, r6_visits in test_cases:
    records[5]["visits"] = r6_visits
    print("=" * 50)
    print("學號", student_id, test_name, "R6設定", records[5])

    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    for record in records:
        rid = record["id"]
        visits = record["visits"]
        raw_orders = record["raw_orders"]

        if raw_orders is None:
            counts["缺漏"] += 1
            print(rid, "狀態: 缺漏")
        else:
            try:
                orders = int(raw_orders)
            except ValueError:
                counts["格式錯誤"] += 1
                print(rid, "狀態: 格式錯誤")
            else:
                if not (0 <= orders <= visits):
                    counts["範圍錯誤"] += 1
                    print(rid, "狀態: 範圍錯誤")
                else:
                    counts["有效"] += 1
                    total_visits += visits
                    total_orders += orders
                    if visits > 0:
                        single_rate = orders / visits
                    else:
                        single_rate = None
                    print(rid, "狀態: 有效", "兌換次數:", orders, "單筆轉換率:", single_rate)

    if total_visits > 0:
        overall_rate = total_orders / total_visits
    else:
        overall_rate = None

    print("分類筆數:", counts)
    print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)

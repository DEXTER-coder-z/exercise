entries = [
    {'item': '早饭', 'cost': 8},
    {'item': '地铁', 'cost': 4},
    {'item': '午饭', 'cost': 25},
    {'item': '奶茶', 'cost': 12.5},
]
# 先准备合计 total
# 用 for 循环：每一笔打印一行「早饭 8.00 元」，再把金额加进 total
# 最后打印「合计：49.50 元」
total=0
for entry in entries:
    print(f"{entry['item']} {entry['cost']:.2f} 元")
    total=total+entry['cost']
    
    
    
print(f"合计：{total:.2f} 元")

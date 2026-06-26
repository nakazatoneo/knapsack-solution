# knapsack.py
# ナップサックの容量
capacity = 45

# 18種類の品物のデータ (容量と値段)
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
values  = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
n = len(weights)

max_value = 0
best_combination = []

# 0から2^18-1までのすべてのパターン(262,144通り)を試す総当たり法
for i in range(1 << n):
    current_weight = 0
    current_value = 0
    current_combination = []

    # 各ビットをチェックして、品物をナップサックに入れるか判定
    for j in range(n):
        if (i >> j) & 1:
            current_weight += weights[j]
            current_value += values[j]
            current_combination.append(j + 1) # 品物番号は1から18として扱う

    # 容量制限の45以下であり、かつこれまでの最大値段を上回った場合、記録を更新
    if current_weight <= capacity and current_value > max_value:
        max_value = current_value
        best_combination = current_combination

# 結果の出力
print(f"ナップサックの容量: {capacity}")
print(f"選んだ品物の組み合わせ (品物番号): {best_combination}")
print(f"値段の最大値: {max_value}")
import time

# ナップサックの容量と18種類の品物データ
capacity = 45
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
values  = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
n = len(weights)

print(f"品物の数: {n}個 / ナップサックの容量: {capacity}\n")

# ==========================================
# 1. 総当たり法 (Brute Force)
# ==========================================
start_time_bf = time.time()
max_value_bf = 0
best_combination_bf = []

for i in range(1 << n):
    current_weight = 0
    current_value = 0
    current_combination = []
    
    for j in range(n):
        if (i >> j) & 1:
            current_weight += weights[j]
            current_value += values[j]
            current_combination.append(j + 1)
            
    if current_weight <= capacity and current_value > max_value_bf:
        max_value_bf = current_value
        best_combination_bf = current_combination

end_time_bf = time.time()
time_bf = end_time_bf - start_time_bf

# ==========================================
# 2. 動的計画法 (Dynamic Programming)
# ==========================================
start_time_dp = time.time()

# DPテーブルの初期化
dp = [[0] * (capacity + 1) for _ in range(n + 1)]

for i in range(n):
    for w in range(capacity + 1):
        if w >= weights[i]:
            dp[i+1][w] = max(dp[i][w], dp[i][w - weights[i]] + values[i])
        else:
            dp[i+1][w] = dp[i][w]

max_value_dp = dp[n][capacity]

# 選んだ品物の組み合わせを復元
w = capacity
best_combination_dp = []
for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        best_combination_dp.append(i)
        w -= weights[i-1]
best_combination_dp.reverse()

end_time_dp = time.time()
time_dp = end_time_dp - start_time_dp

# ==========================================
# 結果の出力
# ==========================================
print("【総当たり法】")
print(f"最大値段: {max_value_bf}")
print(f"組み合わせ: {best_combination_bf}")
print(f"処理時間: {time_bf:.6f} 秒\n")

print("【動的計画法】")
print(f"最大値段: {max_value_dp}")
print(f"組み合わせ: {best_combination_dp}")
print(f"処理時間: {time_dp:.6f} 秒\n")

# 速度の比較
if time_dp > 0:
    speedup = time_bf / time_dp
    print(f"★ 結果: 動的計画法は総当たり法よりも約 {speedup:.1f} 倍高速！")
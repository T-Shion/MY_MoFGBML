import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def get_pair_indices(n):
    """重複なしで行のインデックスペアを生成"""
    pairs = []
    for i in range(n):
        for j in range(i+1, n):
            pairs.append((i, j))
    return pairs

def plot_solution_pairs(df_solutions, color, label=None):
    """解をプロット（ペアの探索は行うが、線は描画しない）"""
    # 重複なしで行のペアを探索（必要に応じて使用可能）
    pairs = get_pair_indices(len(df_solutions))
    
    # 各解を点でプロット
    if len(df_solutions.columns) >= 2:
        plt.scatter(df_solutions.iloc[:, 0], df_solutions.iloc[:, 1], 
                   color=color, s=20, alpha=0.7, label=label)


FUN_files = ['FUN-3000.csv', 'FUN-60000.csv', 'FUN-120000.csv', 'FUN-180000.csv', 'FUN-240000.csv', 'FUN-300000.csv']
fish_name = ['dojo_CS5_merge_riv']
trial = 'trial1' + '5'
folder = 'C:\\Users\\TakasakiShion\\Documents\\用水路\\目的関数変更\\results\\merge_river\\' +  fish_name[0] + '\\' + fish_name[0] + '\\' + trial + '\\'

# 色のリスト
colors = ['red', 'blue', 'green', 'orange', 'purple', 'brown']

# 各ファイルを読み込んでプロット
for idx, fun_file in enumerate(FUN_files):
    # ヘッダーなし、インデックスなしでCSVファイルを読み込む
    df_solutions = pd.read_csv(folder + fun_file, header=None)
    
    # ペアを探索してプロット
    label = fun_file.replace('.csv', '')
    plot_solution_pairs(df_solutions, color=colors[idx % len(colors)], label=label)

plt.xlabel('Objective 1 (ErrorRate_irri)', fontsize=12)
plt.ylabel('Objective 2 (ErrorRate_nonirri)', fontsize=12)
plt.title('Transition of Solutions', fontsize=14)
plt.legend(fontsize=8)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
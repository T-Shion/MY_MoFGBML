# -*- coding: utf-8 -*-
"""
月の循環性を考慮した三角型メンバーシップ関数の可視化
各月は2つの三角形で構成され、完全な循環構造を持つ
Created: 2025-10-07
"""

import numpy as np
import matplotlib.pyplot as plt

# 日本語フォント設定
plt.rcParams['font.sans-serif'] = ['MS Gothic', 'Yu Gothic', 'Meiryo']
plt.rcParams['axes.unicode_minus'] = False

def triangular_membership(x, left, peak, right):
    """三角型メンバーシップ関数"""
    mu = np.zeros_like(x)
    
    # 左側の傾斜
    mask_left = (x >= left) & (x < peak)
    if peak != left:
        mu[mask_left] = (x[mask_left] - left) / (peak - left)
    
    # ピーク
    mu[x == peak] = 1.0
    
    # 右側の傾斜
    mask_right = (x > peak) & (x <= right)
    if right != peak:
        mu[mask_right] = (right - x[mask_right]) / (right - peak)
    
    return mu


def print_cyclic_month_parameters():
    """各月の循環型メンバーシップ関数のパラメータを表示"""
    print("=" * 90)
    print("月の循環性を考慮した三角型メンバーシップ関数のパラメータ")
    print("=" * 90)
    print("各月は2つの三角形で構成され、完全な循環構造を持つ")
    print("=" * 90)
    
    # 月のデータ
    months_data = [
        ("1月", [[-2/11, 0, 2/11], [10/11, 12/11, 14/11]]),
        ("2月", [[-1/11, 1/11, 3/11], [11/11, 13/11, 15/11]]),  # 推測
        ("3月", [[0, 2/11, 4/11], [12/11, 14/11, 16/11]]),
        ("4月", [[1/11, 3/11, 5/11], [13/11, 15/11, 17/11]]),
        ("5月", [[2/11, 4/11, 6/11], [14/11, 16/11, 18/11]]),
        ("6月", [[3/11, 5/11, 7/11], [15/11, 17/11, 19/11]]),
        ("7月", [[4/11, 6/11, 8/11], [16/11, 18/11, 20/11]]),
        ("8月", [[5/11, 7/11, 9/11], [17/11, 19/11, 21/11]]),
        ("9月", [[6/11, 8/11, 10/11], [18/11, 20/11, 22/11]]),
        ("10月", [[7/11, 9/11, 11/11], [19/11, 21/11, 23/11]]),
        ("11月", [[8/11, 10/11, 12/11], [20/11, 22/11, 24/11]]),
        ("12月", [[9/11, 11/11, 13/11], [-3/11, -1/11, 1/11]]),
    ]
    
    # ユーザーが提供した正確なデータで上書き
    months_data[0] = ("1月", [[-2/11, 0, 2/11], [10/11, 12/11, 14/11]])
    months_data[1] = ("2月", [[-1/11, 1/11, 3/11], None])  # 第2三角形は不明
    months_data[2] = ("3月", [[0, 2/11, 4/11], None])
    months_data[3] = ("4月", [[1/11, 3/11, 5/11], None])
    months_data[4] = ("5月", [[2/11, 4/11, 6/11], None])
    months_data[5] = ("6月", [[3/11, 5/11, 7/11], None])
    months_data[6] = ("7月", [[4/11, 6/11, 8/11], None])
    months_data[7] = ("8月", [[5/11, 7/11, 9/11], None])
    months_data[8] = ("9月", [[6/11, 8/11, 10/11], None])
    months_data[9] = ("10月", [[7/11, 9/11, 11/11], None])
    months_data[10] = ("11月", [[8/11, 10/11, 12/11], None])
    months_data[11] = ("12月", [[9/11, 11/11, 13/11], [-3/11, -1/11, 1/11]])
    
    for month_name, triangles in months_data:
        tri1 = triangles[0]
        tri2 = triangles[1]
        
        print(f"\n【{month_name}】")
        print(f"  三角形1: [{tri1[0]:7.4f}, {tri1[1]:7.4f}, {tri1[2]:7.4f}]", end="")
        print(f"  = [{tri1[0]*11:.0f}/11, {tri1[1]*11:.0f}/11, {tri1[2]*11:.0f}/11]")
        
        if tri2:
            print(f"  三角形2: [{tri2[0]:7.4f}, {tri2[1]:7.4f}, {tri2[2]:7.4f}]", end="")
            print(f"  = [{tri2[0]*11:.0f}/11, {tri2[1]*11:.0f}/11, {tri2[2]*11:.0f}/11]")
        else:
            print(f"  三角形2: (範囲外のため省略)")
    
    print("\n" + "=" * 90)
    print("\n【重要な特徴】")
    print("✓ 1月は2つの三角形を持つ：[-2/11, 0, 2/11] と [10/11, 12/11, 14/11]")
    print("  → 第2三角形は12月の後ろに続く（12/11 ≈ 1.09）")
    print("✓ 12月は2つの三角形を持つ：[9/11, 11/11, 13/11] と [-3/11, -1/11, 1/11]")
    print("  → 第2三角形は1月の前に来る（-1/11 ≈ -0.09）")
    print("✓ これにより完全な循環構造が実現される")
    print("=" * 90)


def visualize_cyclic_month_membership_extended():
    """
    月の循環性を考慮したメンバーシップ関数を可視化（拡張範囲版）
    x軸を[-0.3, 1.3]に拡張して、循環構造を視覚化
    """
    # x軸の範囲を拡張
    x = np.linspace(-0.3, 1.3, 2000)
    
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # 月の名前
    month_names = ['1月', '2月', '3月', '4月', '5月', '6月', 
                   '7月', '8月', '9月', '10月', '11月', '12月']
    
    # カラーマップ
    colors = plt.cm.tab20(np.linspace(0, 1, 12))
    
    # 1月: 2つの三角形
    mu1_tri1 = triangular_membership(x, -2/11, 0, 2/11)
    mu1_tri2 = triangular_membership(x, 10/11, 12/11, 14/11)
    mu1 = np.maximum(mu1_tri1, mu1_tri2)
    ax.plot(x, mu1, color=colors[0], linewidth=2.5, label='1月 (循環)', alpha=0.8)
    
    # 2月〜11月: 各月1つの三角形（メイン）
    for month_i in range(1, 11):
        peak = month_i / 11.0
        left = peak - 2/11
        right = peak + 2/11
        
        mu = triangular_membership(x, left, peak, right)
        ax.plot(x, mu, color=colors[month_i], linewidth=2, 
                label=f'{month_names[month_i]} (ピーク={peak:.3f})', alpha=0.7)
    
    # 12月: 2つの三角形
    mu12_tri1 = triangular_membership(x, 9/11, 11/11, 13/11)
    mu12_tri2 = triangular_membership(x, -3/11, -1/11, 1/11)
    mu12 = np.maximum(mu12_tri1, mu12_tri2)
    ax.plot(x, mu12, color=colors[11], linewidth=2.5, label='12月 (循環)', 
            alpha=0.8, linestyle='--')
    
    # 正規化範囲 [0, 1] を強調
    ax.axvline(0, color='red', linestyle='-', linewidth=2.5, alpha=0.7, 
               label='正規化範囲 [0, 1]')
    ax.axvline(1, color='red', linestyle='-', linewidth=2.5, alpha=0.7)
    ax.axvspan(0, 1, alpha=0.05, color='blue', label='有効範囲')
    
    # グリッド
    ax.grid(True, alpha=0.3)
    
    # ラベルとタイトル
    ax.set_xlabel('正規化された月 (1月=0, 12月=1)', fontsize=14)
    ax.set_ylabel('メンバーシップ度', fontsize=14)
    ax.set_title('月の循環性を考慮した三角型メンバーシップ関数（拡張範囲表示）\n'
                 '1月と12月は2つの三角形で構成され、完全な循環構造を持つ', 
                 fontsize=16, fontweight='bold')
    
    # 軸の範囲
    ax.set_xlim(-0.3, 1.3)
    ax.set_ylim(-0.05, 1.1)
    
    # 凡例
    ax.legend(loc='upper right', ncol=2, fontsize=8, framealpha=0.9)
    
    plt.tight_layout()
   # lt.savefig('MoFGBML_Basic/cyclic_month_membership_extended.png', dpi=300, bbox_inches='tight')
    print("\n図を保存しました: cyclic_month_membership_extended.png")
    plt.show()


def visualize_cyclic_month_membership_clipped():
    """
    月の循環性を考慮したメンバーシップ関数を可視化（[0,1]範囲版）
    実際の入力値が[0,1]に制限される場合の表示
    """
    # x軸の範囲は[0, 1]
    x = np.linspace(0, 1, 1000)
    
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # 月の名前
    month_names = ['1月', '2月', '3月', '4月', '5月', '6月', 
                   '7月', '8月', '9月', '10月', '11月', '12月']
    
    # カラーマップ
    colors = plt.cm.tab20(np.linspace(0, 1, 12))
    
    # 1月: 2つの三角形（範囲内に制限）
    mu1_tri1 = triangular_membership(x, -2/11, 0, 2/11)  # [0, 2/11]の範囲のみ有効
    mu1_tri2 = triangular_membership(x, 10/11, 12/11, 14/11)  # [10/11, 1]の範囲のみ有効
    mu1 = np.maximum(mu1_tri1, mu1_tri2)
    ax.plot(x, mu1, color=colors[0], linewidth=2.5, label='1月 (循環)', alpha=0.8)
    
    # 2月〜11月: 各月1つの三角形（メイン）
    for month_i in range(1, 11):
        peak = month_i / 11.0
        left = peak - 2/11
        right = peak + 2/11
        
        mu = triangular_membership(x, left, peak, right)
        ax.plot(x, mu, color=colors[month_i], linewidth=2, 
                label=f'{month_names[month_i]} (ピーク={peak:.3f})', alpha=0.7)
    
    # 12月: 2つの三角形（範囲内に制限）
    mu12_tri1 = triangular_membership(x, 9/11, 11/11, 13/11)  # [9/11, 1]の範囲のみ有効
    mu12_tri2 = triangular_membership(x, -3/11, -1/11, 1/11)  # [0, 1/11]の範囲のみ有効
    mu12 = np.maximum(mu12_tri1, mu12_tri2)
    ax.plot(x, mu12, color=colors[11], linewidth=2.5, label='12月 (循環)', 
            alpha=0.8, linestyle='--')
    
    # グリッド
    ax.grid(True, alpha=0.3)
    
    # ラベルとタイトル
    ax.set_xlabel('正規化された月 (1月=0, 12月=1)', fontsize=14)
    ax.set_ylabel('メンバーシップ度', fontsize=14)
    ax.set_title('月の循環性を考慮した三角型メンバーシップ関数（[0,1]範囲）\n'
                 '入力値が[0,1]に制限される実際の使用時の表示', 
                 fontsize=16, fontweight='bold')
    
    # 軸の範囲
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.05, 1.1)
    
    # 凡例
    ax.legend(loc='upper right', ncol=2, fontsize=8, framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig('MoFGBML_Basic/cyclic_month_membership_clipped.png', dpi=300, bbox_inches='tight')
    print("図を保存しました: cyclic_month_membership_clipped.png")
    plt.show()


if __name__ == "__main__":
    print("=" * 90)
    print("月の循環性を考慮したメンバーシップ関数の可視化")
    print("=" * 90)
    
    # パラメータを表示
    print_cyclic_month_parameters()
    
    print("\n\nメンバーシップ関数を可視化します...")
    print("-" * 90)
    
    # 拡張範囲版（循環構造を視覚化）
    print("\n1. 拡張範囲版（x軸: [-0.3, 1.3]）- 循環構造を視覚化")
    visualize_cyclic_month_membership_extended()
    
    # [0,1]範囲版（実際の使用時）
    print("\n2. [0,1]範囲版 - 実際の入力値が[0,1]に制限される場合")
    visualize_cyclic_month_membership_clipped()
    
    print("\n" + "=" * 90)
    print("可視化が完了しました！")
    print("=" * 90)


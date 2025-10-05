import numpy as np
import matplotlib.pyplot as plt

def triangular_membership(x, c, width):
    """
    三角型メンバーシップ関数の定義
    Parameters:
        x (numpy array): 入力値の配列
        c (float): メンバーシップ関数の中心
        width (float): メンバーシップ関数の広がり
    Returns:
        numpy array: メンバーシップ値の配列
    """
    return np.maximum(0, 1 - np.abs(x - c) / width)

# 入力値の範囲
x_values = np.linspace(0, 10, 1000)

# メンバーシップ関数のパラメータ
c1 = 0  # 1つ目の分割の中心
#c2 = 1.25  # 2つ目の分割の中心
c3 = 2.5  # 3つ目の分割の中心
#c4 = 3.75
c5 = 5
#c6 = 6
c7 = 7.5
#c8 = 8
c9 = 10
width = 2.5  # メンバーシップ関数の広がり

# メンバーシップ関数の計算
membership_values1 = triangular_membership(x_values, c1, width)
#membership_values2 = triangular_membership(x_values, c2, width)
membership_values3 = triangular_membership(x_values, c3, width)
#membership_values4 = triangular_membership(x_values, c4, width)
membership_values5 = triangular_membership(x_values, c5, width)
#membership_values6 = triangular_membership(x_values, c6, width)
membership_values7 = triangular_membership(x_values, c7, width)
#membership_values8 = triangular_membership(x_values, c8, width)
membership_values9 = triangular_membership(x_values, c9, width)

# グラフの描画
plt.plot(x_values, membership_values1, color = 'black')
#plt.plot(x_values, membership_values2, color = 'black')
plt.plot(x_values, membership_values3, color = 'black')
#plt.plot(x_values, membership_values4, color = 'black')
plt.plot(x_values, membership_values5, color = 'black')
#plt.plot(x_values, membership_values6, color = 'black')
plt.plot(x_values, membership_values7, color = 'black')
#plt.plot(x_values, membership_values8, color = 'black')
plt.plot(x_values, membership_values9, color = 'black')
plt.fill_between(x_values, 0, membership_values9, where=(membership_values9 > 0), color='black', alpha=1)

plt.xticks([0,10])
plt.yticks([0,1])
plt.xlabel('Input')
plt.ylabel('Membership Value')
plt.legend()
plt.grid(True)
plt.show()

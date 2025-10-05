import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegressionCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

import pandas as pd
import matplotlib.pyplot as plt

riv = '府中用水'
fish_name = 'dojo'
csv_file = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/{}/Nomalization(WD~CONm)_{}.csv'.format(riv,fish_name)

def Elastic_net(csv_file):
    data = pd.read_csv(csv_file)

    dataset = data.drop(['ID','Time','Yr','CS','ST','Fish'], axis=1)
    X = dataset.values
    y = data['Fish'].values

    # データをトレーニングセットとテストセットに分割
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    # 標準化とElastic Net正則化を含むロジスティック回帰モデルの作成
    model = make_pipeline(StandardScaler(),
                      LogisticRegressionCV(
                          Cs=10,
                          cv=5,
                          penalty='elasticnet',
                          solver='saga',
                          l1_ratios=np.linspace(0, 1, 10),
                          max_iter=10000,
                          random_state=42))
    # モデルのトレーニング
    model.fit(X_train, y_train)
    # 予測
    y_pred = model.predict(X_test)

    # 精度の評価
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy:.2f}")

    # ロジスティック回帰モデルの係数を抽出
    log_reg = model.named_steps['logisticregressioncv']
    coefficients = log_reg.coef_.flatten()

    # 特徴量の名前と係数をデータフレームにまとめる
    feature_names = dataset.columns
    coef_df = pd.DataFrame({'Feature': feature_names, 'Coefficient': coefficients})

    # 係数の絶対値が大きい順に並べ替える
    coef_df = coef_df.reindex(coef_df['Coefficient'].abs().sort_values(ascending=False).index)

    # 可視化
    plt.figure(figsize=(10, 6))
    plt.barh(coef_df['Feature'], coef_df['Coefficient'])
    plt.xlabel('Coefficient Value')
    plt.ylabel('Feature')
    plt.title('Feature Importance based on Logistic Regression Coefficients')
    plt.gca().invert_yaxis()  # 高い係数が上に来るように反転
    plt.show()

    # ゼロでない係数の数を確認
    non_zero_coefficients = np.sum(coefficients != 0)
    print(f"Number of non-zero coefficients: {non_zero_coefficients}")

    # 係数の分布を可視化
    plt.figure(figsize=(8, 6))
    plt.hist(coefficients, bins=30, edgecolor='k')
    plt.xlabel('Coefficient Value')
    plt.ylabel('Frequency')
    plt.title('Distribution of Coefficient Values')
    plt.show()
    # 最適なL1比と正則化パラメータを確認
    best_l1_ratio = log_reg.l1_ratios_[log_reg.Cs_.argmax()]
    best_C = log_reg.Cs_.max()

    print(f"Best L1 Ratio: {best_l1_ratio}")
    print(f"Best C (inverse of regularization strength): {best_C}")



Elastic_net(csv_file)
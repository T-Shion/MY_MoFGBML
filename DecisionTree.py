import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
import optuna
import joblib  # モデルの保存に使用

def DecisionTree(X,y,random,fish_name):
    # データを訓練データとテストデータに分割（80%訓練、20%テスト）
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random)

    # Optunaでの目的関数
    def objective(trial):
        # ハイパーパラメータの探索範囲を定義
        max_depth = trial.suggest_int('max_depth', 1, 32)
        min_samples_split = trial.suggest_int('min_samples_split', 2, 50)
        min_samples_leaf = trial.suggest_int('min_samples_leaf', 1, 50)
        
        criterion = trial.suggest_categorical('criterion', ['gini', 'entropy'])
        splitter = trial.suggest_categorical('splitter', ['best', 'random'])

        # 決定木モデルを構築
        model = DecisionTreeClassifier(
            max_depth=max_depth,
            min_samples_split=min_samples_split,
            min_samples_leaf=min_samples_leaf,
            
            criterion=criterion,
            splitter=splitter,
            random_state=random
            
        )
        
        # モデルを訓練データにフィット
        model.fit(X_train, y_train)
        
        # テストデータに対する予測
        y_pred = model.predict(X_test)
        
        # 精度を計算
        accuracy = accuracy_score(y_test, y_pred)
        return accuracy

    # Optunaで最適化を実行
    study = optuna.create_study(direction='maximize')  # 最大化を目指す
    study.optimize(objective, n_trials=500)  # 試行回数は50回

    # 最適なハイパーパラメータとスコアを表示
    print("Best hyperparameters: {}".format(study.best_params))
    print("Best accuracy: {:.4f}".format(study.best_value))

    # 最適なハイパーパラメータでモデルを構築
    best_params = study.best_params
    best_model = DecisionTreeClassifier(
        max_depth=best_params['max_depth'],
        min_samples_split=best_params['min_samples_split'],
        min_samples_leaf=best_params['min_samples_leaf'],
        
        criterion=best_params['criterion'],
        splitter=best_params['splitter'],
        random_state=random
    )

    # 最適なモデルを訓練データで訓練
    best_model.fit(X_train, y_train)

    # モデルをファイルに保存
    joblib.dump(best_model, 'c:/Users/TakasakiShion/Documents/用水路/iFuzzy2024-2/results-2-5/DecisionTree/best_decision_tree_model_{}{}.pkl'.format(fish_name,random+1))
    print("モデルを保存しました。")

fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko']#
"""
for fishnum in range (len(fish_name)):
    file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/府中用水/'
    file_name = file_folder + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[fishnum])
    data = pd.read_csv(file_name)
    data_2 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled2 = data_2.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled2['MON'] = df_shuffled2['MON']* -1

    y = df_shuffled2['Fish'].values
    df2 = df_shuffled2.drop(['Fish'],axis= 1)
    X = df2.values

    for randomstate in range(5):
        DecisionTree(X,y,randomstate,fish_name[fishnum])
"""

#決定木モデルの読み込み
fish_average_accuracy = []
for fishnum in range (len(fish_name)):
    file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/府中用水/'
    file_name = file_folder + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[fishnum])
    data = pd.read_csv(file_name)
    data_2 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled2 = data_2.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled2['MON'] = df_shuffled2['MON']* -1

    y = df_shuffled2['Fish'].values
    df2 = df_shuffled2.drop(['Fish'],axis= 1)
    X = df2.values

    accuracy_sum = 0
    for randomstate in range(5):
     # モデルの読み込み（後で使用するための例）
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=randomstate)
        loaded_model = joblib.load('c:/Users/TakasakiShion/Documents/用水路/iFuzzy2024-2/results-2-5/DecisionTree/best_decision_tree_model_{}{}.pkl'.format(fish_name[fishnum],randomstate+1))
        
        # モデルで再度予測を行って精度を確認（読み込んだモデル）
        loaded_y_pred = loaded_model.predict(X_test)
        loaded_accuracy = accuracy_score(y_test, loaded_y_pred)
        accuracy_sum = accuracy_sum + loaded_accuracy
    # モデルを可視化
    plt.figure(figsize=(12, 8))
    plot_tree(loaded_model, filled=True,  rounded=True)
    plt.title("Loaded Decision Tree")
    plt.savefig('c:/Users/TakasakiShion/Documents/用水路/iFuzzy2024-2/results-2-5/figure/Decision_Tree_{}'.format(fish_name[fishnum]))
    plt.show()
    fish_average_accuracy.append(accuracy_sum / 5)

print(fish_average_accuracy)

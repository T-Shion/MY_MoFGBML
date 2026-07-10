import optuna
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score
import math
import joblib
import os

def optuna_RandomForest_Single(train_file, test_file, random_state):
    """
    1つ（1月分）の学習データ・テストデータだけを受け取り、
    その月のデータに完全に最適化された固有の識別器を1つ作って結果を返す関数。
    """
    # データの読み込み
    train_data = pd.read_csv(train_file)
    test_data = pd.read_csv(test_file)
    
    # 不要な列の削除
    train_data = train_data.drop(['Time','Yr','CS','ST', 'MON'], axis=1, errors='ignore')
    test_data = test_data.drop(['Time','Yr','CS','ST', 'MON'], axis=1, errors='ignore')
    
    # 目的変数と説明変数の分離
    y_train = train_data['Fish'].values
    X_train = train_data.drop(['Fish'], axis=1).values
    
    y_test = test_data['Fish'].values
    X_test = test_data.drop(['Fish'], axis=1).values

    # Optunaの目的関数
    def objective(trial):
        n_estimators = trial.suggest_int('n_estimators', 10, 150)
        max_depth = trial.suggest_int('max_depth', 2, 32)
        min_samples_split = trial.suggest_int('min_samples_split', 2, 50)
        min_samples_leaf = trial.suggest_int('min_samples_leaf', 1, 50)
        max_features = trial.suggest_categorical('max_features', ['sqrt', 'log2', None])
        criterion = trial.suggest_categorical('criterion', ['gini', 'entropy'])

        clf = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            min_samples_split=min_samples_split,
            min_samples_leaf=min_samples_leaf,
            max_features=max_features,
            criterion=criterion,
            random_state=random_state,
            n_jobs=-1
        )
        
        # Testデータは使わず、Trainデータ内だけでさらに5分割交差検証してパラメータを評価
        score = cross_val_score(clf, X_train, y_train, cv=5, n_jobs=-1, scoring='accuracy').mean()
        return score

    # Optunaによる最適化（この月のデータ専用の最強パラメータを探す）
    study = optuna.create_study(direction='maximize')
    study.optimize(objective, n_trials=100) 

    # 見つかった「この月専用のベストパラメータ」を取得
    best_params = study.best_params
    best_clf = RandomForestClassifier(
        n_estimators=best_params['n_estimators'],
        max_depth=best_params['max_depth'],
        min_samples_split=best_params['min_samples_split'],
        min_samples_leaf=best_params['min_samples_leaf'],
        max_features=best_params['max_features'],
        criterion=best_params['criterion'],
        random_state=random_state,
        n_jobs=-1
    )
    
    # 最終モデルの訓練（この月のTrainデータ全量を使って学習）
    best_clf.fit(X_train, y_train)

    # 学習データに対する誤識別率を計算
    y_train_pred = best_clf.predict(X_train)
    train_accuracy = accuracy_score(y_train, y_train_pred)
    train_error_rate = 1.0 - train_accuracy

    # テストデータに対する識別率と誤識別率を計算
    y_pred = best_clf.predict(X_test)
    test_accuracy = accuracy_score(y_test, y_pred)
    test_error_rate = 1.0 - test_accuracy

    # 各決定木のノード数、枝数、深さの平均値を計算
    n_nodes = []
    n_leaves = []
    max_depths = []
    for tree in best_clf.estimators_:
        n_nodes.append(tree.tree_.node_count)
        n_leaves.append(tree.get_n_leaves())
        max_depths.append(tree.tree_.max_depth)

    # 識別器(best_clf)そのものと、追加の精度指標も返すように変更
    return np.mean(n_nodes), np.mean(n_leaves), np.mean(max_depths), train_error_rate, test_error_rate, best_clf


if __name__ == "__main__":
    
    fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko']
    randomstate = 0  # 一旦シードは0固定（1回だけ回す設定）
    
    # モデルとCSVを保存するベースディレクトリ（適宜変更してください）
    BASE_SAVE_DIR = 'C:/Users/TakasakiShion/Documents/用水路/FSS_2026/RESULT_RandomForest/Random_fold'

    for i in range(len(fish_name)):
        print(f"=== {fish_name[i]} の最適化を開始 ===")
        
        all_nodes = []
        all_leaves = []
        all_depths = []
        all_train_errors = []
        all_test_errors = []
        
        # CSV記録用のリスト
        results_list = []

        # この魚種のモデルを保存する専用フォルダを作成
        model_save_dir = os.path.join(BASE_SAVE_DIR, fish_name[i])
        os.makedirs(model_save_dir, exist_ok=True)

        # 1月〜12月まで、一つ一つのファイルに対して独立して最適化して識別器を作る
        for m in range(1, 13):
            train_file = f'C:/Users/TakasakiShion/Documents/用水路/FSS_2026/DATA/CSV_Random/{fish_name[i]}_train_fold_{m}.csv'
            test_file  = f'C:/Users/TakasakiShion/Documents/用水路/FSS_2026/DATA/CSV_Random/{fish_name[i]}_test_fold_{m}.csv'
            
            print(f"  -> 月 {m} の最適化を実行中...")
            # 関数から識別器（clf）や新しい指標を受け取る
            node, leaves, depth, train_err, test_err, clf = optuna_RandomForest_Single(train_file, test_file, randomstate)
            
            all_nodes.append(node)
            all_leaves.append(leaves)
            all_depths.append(depth)
            all_train_errors.append(train_err)
            all_test_errors.append(test_err)
            
            # 結果をリストに保存
            results_list.append({
                'Month': m,
                'Train_ErrorRate': train_err,
                'Test_ErrorRate': test_err,
                'Nodes': node,
                'Leaves': leaves,
                'Depth': depth
            })
            
            # 識別器自体を保存（joblibを使用）
            model_path = os.path.join(model_save_dir, f'model_random_{m}.pkl')
            joblib.dump(clf, model_path)
            
            print(f"     [結果] 学習データ誤識別率: {train_err:.4f}, テストデータ誤識別率: {test_err:.4f}, ノード数: {node:.1f}, 深さ: {depth:.1f}")
            print(f"     [保存] モデルを保存しました: {model_path}")
        
        # 12個の独立した識別器が完成したので、それぞれの要素の平均を計算する
        mean_train_err = np.mean(all_train_errors)
        mean_test_err = np.mean(all_test_errors)
        mean_node = np.mean(all_nodes)
        mean_leaves = np.mean(all_leaves)
        mean_depth = np.mean(all_depths)
        
        # 全結果をCSVとして保存
        df_results = pd.DataFrame(results_list)
        # 平均値の行を追加
        df_results.loc['Average'] = df_results.mean(numeric_only=True)
        df_results.at['Average', 'Month'] = 'Average'
        
        csv_save_path = os.path.join(BASE_SAVE_DIR, f'{fish_name[i]}_CV_Results.csv')
        df_results.to_csv(csv_save_path, index=False, encoding='utf-8-sig')
        
        print(f"\n【{fish_name[i]} 最終結果（12個の識別器の平均）】")
        print(f"平均 学習データ誤識別率: {mean_train_err:.4f}, 平均 テストデータ誤識別率: {mean_test_err:.4f}, 平均ノード数: {mean_node:.1f}, 平均深さ: {mean_depth:.1f}")
        print(f"結果一覧をCSVに保存しました: {csv_save_path}\n")

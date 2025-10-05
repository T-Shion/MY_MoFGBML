import pandas as pd
# 必要なライブラリをインポート
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt
import numpy as np
import statistics
import csv

"""
RF学習用データの作成
IDが載っているデータから質的変数と量的変数で切り離す
学習を行ってモデルの成型
モデルに量的変数を掛けることによって出力（クラス）
もとのdataframeの'fish'に出力を入れて変更していく
"""
def random_forest_dataset(file_name_1,output_folder,file_name):#RF_traindata
    df_1 = pd.read_csv(file_name_1)
    train_data_1 = df_1.drop(['ID','Time','Yr','MON','ST','Fish'], axis=1)
    X = train_data_1.values
    y = df_1['Fish'].values
    
    # データをトレーニングセットとテストセットに分割
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
    # ランダムフォレストモデルを初期化
    rf_model = RandomForestClassifier(n_estimators=100, random_state=1)
    # モデルをトレーニング
    rf_model.fit(X_train, y_train)

    #学習用
    y_pred = rf_model.predict(X_test)
    #学習用
    accuracy = accuracy_score(y_test, y_pred)
    
    #完成されたモデルから全データの出力値を予測
    change_label_by_rf = rf_model.predict(X)
    #chage_label
    df_1['Fish'] = change_label_by_rf

    df_1.to_csv(output_folder + file_name,index=False)
    
"""
#fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko']
fish_name = ["aburahaya","ayu","dojo","funa","hotoke.dojo","kamatsuka","kawamutsu","koi","kokuchi.bass","medaka","motsugo","mugitsuku","namazu","nigoi","oikawa","shima.dojo","sugomoroko","takahaya","tamoroko","yoshinobori"]

#file_folder = 'C:/Users/TakasakiShion/Documents/用水路//データ関係/灌漑期分割データ（正規化）/非灌漑期/cross_validation/'
file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/矢川/cross_validation/非灌漑期/'

output_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/矢川/cross_validation/非灌漑期/RF学習用データ/'

for j in range(len(fish_name)):
    for num in range(5):
        file_name = 'Nomalization(WD~CONm)_{}_cal_1-{}.csv'.format(fish_name[j],num+1)
        input_file_name_1 = file_folder + file_name
        random_forest_dataset(input_file_name_1,output_folder,file_name)
"""

def random_forest(df_1,df_2,fish,random_seed):
    #データを成形
    
    #df_1 = pd.read_csv(file_name_1)
    train_data_1 = df_1.drop(['ID','Time','Yr','CS','ST','Fish'], axis=1)
    #df_2 = pd.read_csv(file_name_2)
    train_data_2 = df_2.drop(['ID','Time','Yr','CS','ST','Fish'], axis=1)
    
    X = train_data_1.values
    y = df_1['Fish'].values

    X_2 = train_data_2.values
    y_2 = df_2['Fish'].values

    # データをトレーニングセットとテストセットに分割
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state = random_seed)
    # ランダムフォレストモデルを初期化
    rf_model = RandomForestClassifier(n_estimators=100, random_state = random_seed)
    # モデルをトレーニング
    rf_model.fit(X_train, y_train)
    # テストデータで予測
    #学習用
    y_pred = rf_model.predict(X_test)
    #評価用
    #y_pred_accuracy = rf_model.predict(X_2)

    # 分類精度を評価
    #学習用
    accuracy = accuracy_score(y_test, y_pred)
    #評価用
    #accuracy = accuracy_score(y_2, y_pred_accuracy)
    #print(f'Accuracy: {accuracy:.2f}')

    # 分類レポートを表示
    #学習用
    #print('Classification Report:')
    #print(classification_report(y_test, y_pred))
    #評価用
    #print(f"Accuracy on new data: {accuracy}")

    
    # ランダムフォレストモデルから1つの決定木を取得
    """
    tree = rf_model.estimators_[0]

    # 決定木の可視化
    plt.figure(figsize=(10, 8))
    plot_tree(tree, feature_names=train_data_1.columns, class_names=['0', '1'], filled=True)
    plt.show()
    """
    

    importances = rf_model.feature_importances_
    feature_names = train_data_1.columns

    # 特徴量の重要度を可視化
    # 特徴量の重要度をソート
    """
    indices = np.argsort(importances)[::-1]
    sorted_importances = importances[indices]
    sorted_feature_names = np.array(feature_names)[indices]
    plt.tick_params(labelsize=24)
    plt.rc('font', family='Times New Roman')
    plt.figure(figsize=(len(sorted_feature_names), len(sorted_feature_names)*0.6))
    plt.barh(range(len(sorted_importances)), sorted_importances, align='center')
    plt.yticks(range(len(sorted_importances)), sorted_feature_names)  # set_yticksを使用してラベルを設定
    plt.xlabel('Feature Importance',fontsize = 24)
    plt.ylabel('Feature',fontsize = 24)
    plt.tick_params(labelsize=24)
    plt.grid(which= "both", axis="x")
    plt.tight_layout()
    #plt.savefig('C:/Users/TakasakiShion/Documents/用水路/実験結果/データ２/属性選択/府中用水/{}/{}.png'.format(fish,attribution))
    plt.show()
    """
    
    # 各決定木の複雑性の取得
    tree_depths = [tree.get_depth() for tree in rf_model.estimators_]
    tree_leaves = [tree.get_n_leaves() for tree in rf_model.estimators_]
    node_counts = [tree.tree_.node_count for tree in rf_model.estimators_]
    
    return accuracy, sum(tree_depths), sum(tree_leaves), sum(node_counts)




average = []
sum_tree_depths = 0
sum_tree_leaves = 0
sum_node_counts = 0

"""
file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/府中用水/'

#for i in range(len(fish_name)):
for i in range(1):
    sum_tree_depths = 0
    sum_tree_leaves = 0
    sum_node_counts = 0
    #for i in range (1):
    accuracy = []
    for random_seed in range(5):
     #for random_seed in range (5)    
        file_name_1 = file_folder + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[1])
        #file_name_2 = file_folder + 'Nomalization(WD~CONm)_{}_val_1-{}.csv'.format(fish_name[0],j+1)
        df_1 = pd.read_csv(file_name_1)
        train = pd.read_csv(file_name_1)
        #train = df_1.drop(['MON','WD','A','CONm','Vm'],axis=1)
        #train = df_1.drop(['SGm','SCm','MGm','Dm','LGm'],axis=1)
        #train = df_1.drop(['WD','Dm','A','Q','Vm'],axis=1)
        #train = df_1.drop(['SGm','SCm','MGm','CONm','LGm'],axis=1)
        #train = df_1.drop(['A','Vcs','Q','Dm','SGm'],axis=1)
        #mutal_lower['SGm','SCm','MGm']
        #mutal_upper['WD','Vm','A']
        #random['A','Vcs','Q','Dm',SGm']

        df_2 = pd.read_csv(file_name_1)

        a,depth,leaves,node = random_forest(train,df_2,fish_name[1],random_seed)
        accuracy.append(1 - a)
        sum_tree_depths = sum_tree_depths + depth
        sum_tree_leaves = sum_tree_leaves + leaves
        sum_node_counts = sum_node_counts + node
    
    ave = sum(accuracy) / 5
    #std = statistics.stdev(accuracy)
    average.append(ave)
    print(f"average:{average}")
    #print(f"std:{std}")
    print(fish_name[1])
    print (f"1 Tree's Average number of Depths: {sum_tree_depths / 500}")
    print (f"1 Tree's Average number of leaves: {sum_tree_leaves/ 500}")
    print (f"1 Tree's Average number of nodes: {sum_node_counts / 500}")

df = pd.DataFrame(average)
#df.to_csv('C:/Users/TakasakiShion/Documents/用水路/実験結果/データ２/月情報比較(random_seed)/1_MoFGBML/属性削除/month.csv')
"""

file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/府中用水/'
fish_name = ['kawamutsu']
for i in range(1):
    accuracy = []
    for random_seed in range(5):
  
        file_name_1 = file_folder + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[0])
        df_1 = pd.read_csv(file_name_1)
        train = df_1.drop(['A','Manning','MGm','Vm','Dm'],axis=1)

        df_2 = pd.read_csv(file_name_1)

        a,depth,leaves,node = random_forest(train,df_2,fish_name[0],random_seed)
        accuracy.append(1 - a)
        sum_tree_depths = sum_tree_depths + depth
        sum_tree_leaves = sum_tree_leaves + leaves
        sum_node_counts = sum_node_counts + node
    
    ave = sum(accuracy) / 5
    #std = statistics.stdev(accuracy)
    average.append(ave)
    print(f"average:{average}")
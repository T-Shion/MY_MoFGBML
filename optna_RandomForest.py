import optuna
import pandas as pd
import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score
import csv
import math

def optuna_RandomForest(X,y,random):
    #data_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random)
    # Optunaの目的関数
    def objective(trial):
        n_estimators = trial.suggest_int('n_estimators', 10, 150)
        max_depth = trial.suggest_int('max_depth', 2, 32)
        min_samples_split = trial.suggest_int('min_samples_split', 2, 50)
        min_samples_leaf = trial.suggest_int('min_samples_leaf', 1, 50)
        max_features = trial.suggest_categorical('max_features',['sqrt', 'log2', None])
        
        criterion = trial.suggest_categorical('criterion', ['gini', 'entropy'])

        clf = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            min_samples_split=min_samples_split,
            min_samples_leaf=min_samples_leaf,
            max_features=max_features,
            
            criterion=criterion,
            random_state=random,
            n_jobs=-1
        )
        
        #score = cross_val_score(clf, X_train, y_train, cv=3, scoring='accuracy').mean()
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        score = accuracy_score(y_test, y_pred)
        return score

    # Optunaによる最適化
    study = optuna.create_study(direction='maximize')
    study.optimize(objective, n_trials=500)  # 500回の試行

    # 最適化結果の表示
    print('Best hyperparameters: ', study.best_params)

    # 最適化されたハイパーパラメータを使ってモデルを訓練
    best_params = study.best_params
    best_clf = RandomForestClassifier(
        n_estimators=best_params['n_estimators'],
        max_depth=best_params['max_depth'],
        min_samples_split=best_params['min_samples_split'],
        min_samples_leaf=best_params['min_samples_leaf'],
        max_features=best_params['max_features'],

        criterion=best_params['criterion'],
        random_state=random
    )
    best_clf.fit(X_train, y_train)
    """
    # objective_function of Optuna
    def objective(trial):
        n_estimators = trial.suggest_int('n_estimators', 10, 200)#standard_estimator(default) = 100
        max_depth = trial.suggest_int('max_depth', 2, 50)
        min_samples_split = trial.suggest_int('min_samples_split', 2, 20)
        min_samples_leaf = trial.suggest_int('min_samples_leaf', 1, 20)
        max_features = trial.suggest_categorical('max_features', ['auto', 'sqrt', 'log2', None])
        bootstrap = trial.suggest_categorical('bootstrap', [True, False])
        criterion = trial.suggest_categorical('criterion', ['gini', 'entropy'])

        
        clf = RandomForestClassifier(
            n_estimators=n_estimators, 
            max_depth=max_depth, 
            min_samples_split=min_samples_split,
            random_state=random,
            min_samples_leaf=min_samples_leaf,
            max_features=max_features,
            bootstrap=bootstrap,
            criterion=criterion
        )
        
        # クロスバリデーションでの評価
        score = cross_val_score(clf, X_train, y_train, cv=3, scoring='accuracy').mean()
        return score

    # Optunaによる最適化
    study = optuna.create_study(direction='maximize')
    study.optimize(objective, n_trials=100)

    # 最適化結果の表示
    print('Best hyperparameters: ', study.best_params)

    # 最適化されたハイパーパラメータを使ってモデルを訓練
    best_params = study.best_params
    best_clf = RandomForestClassifier(
        n_estimators=best_params['n_estimators'],
        max_depth=best_params['max_depth'],
        min_samples_split=best_params['min_samples_split'],
        random_state=random,
        min_samples_leaf=best_params['min_samples_leaf'],
        max_features=best_params['max_features'],
        bootstrap=best_params['bootstrap'],
        criterion=best_params['criterion']
    )
    best_clf.fit(X_train, y_train)


    """
    # 各決定木のノード数、枝数、深さの平均値を計算
    n_nodes = []
    n_branches = []
    n_leaves = []
    max_depths = []

    estimator = 0
    for tree in best_clf.estimators_:
        n_nodes.append(tree.tree_.node_count)
        n_leaves.append(tree.get_n_leaves())
        n_branches.append(tree.tree_.node_count - tree.get_n_leaves())
        max_depths.append(tree.tree_.max_depth)
        estimator = estimator +1

    # ノード数、枝数、リーフ数、深さの平均を計算
    average_nodes = np.mean(n_nodes)
    average_branches = np.mean(n_branches)
    average_leaves = np.mean(n_leaves)
    average_depth = np.mean(max_depths)

    # テストデータでの評価
    y_pred = best_clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    #print('Test accuracy: ', accuracy)

    return average_nodes,average_leaves,average_depth,accuracy,estimator


#月情報の正規化
def transform_mon_value(x):
    return (x-1)/11

#灌漑期・非灌漑期
def transform_mon_value_irri(x):
    if x == 5 or x == 6 or x == 7 or x == 8 or x == 9 :
        return 1
    else:
        return 2
    
def transform_mon_value_irri_2(x):
    if x == 5 or x == 6 or x == 7 :
        return 1
    elif x == 8 or x == 9 :
        return 2
    else:
        return 3
    
def transform_mon_value_irri_3(x):
    if x == 5 or x == 6 :
        return 1
    elif x == 7 or x == 8 or x == 9 :
        return 2
    else:
        return 3
    
def sin(x):
    sin_val = math.sin((2 * math.pi * x) / 12)
    return (sin_val + 1) / 2

def sin_clo(x):
    if x == 1:
        x ==2
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==2:
        x ==1
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==3:
        x ==12
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==4:
        x ==11
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==5:
        x ==10
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==6:
        x ==9
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==7:
        x ==8
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==8:
        x ==7
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==9:
        x ==6
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==10:
        x ==5
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x== 11:
        x ==4
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2
    elif x==12:
        x ==3
        sin_val = math.sin((2 * math.pi * x) / 12)
        return (sin_val + 1) / 2

def cos(x):
    cos_val = math.cos((2 * math.pi * x) / 12)
    return (cos_val + 1) / 2

def cos_clo(x):
    if x == 1:
        x ==2
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==2:
        x ==1
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==3:
        x ==12
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==4:
        x ==11
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==5:
        x ==10
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==6:
        x ==9
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==7:
        x ==8
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==8:
        x ==7
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==9:
        x ==6
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==10:
        x ==5
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x== 11:
        x ==4
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    elif x==12:
        x ==3
        cos_val = math.sin((2 * math.pi * x) / 12)
        return (cos_val + 1) / 2
    
def fuzzification_1 (x):
    if x == 6 or x == 7 or x == 8  :
        return 1
    elif x == 5 or x == 9:
        return 0.5
    else:
        return 0

def fuzzification_2 (x):
    if x == 7 :
        return 1
    elif x == 5 or x == 9:
        return 1 / 3
    elif x == 6 or x == 8:
        return 2 / 3
    else:
        return 0

def season(x):#気象
    if x == 3 or x == 4 or x ==5:
        return 1
    elif x == 6 or x == 7 or x ==8:
        return 2
    elif x == 9 or x == 10 or x ==11:
        return 3
    elif x == 12 or x == 1 or x ==2:
        return 4

def lunar_calendar(x):#旧暦
    if x == 1 or x == 2 or x ==3:
        return 1
    elif x == 4 or x == 5 or x ==6:
        return 2
    elif x == 7 or x == 8 or x ==9:
        return 3
    elif x == 10 or x == 11 or x ==12:
        return 4
    
def two_month_1 (x):
    if x==1 or x==2:
        return 1
    elif x == 3 or x == 4:
        return 2
    elif x == 5 or x == 6:
        return 3
    elif x == 7 or x == 8:
        return 4
    elif x == 9 or x == 10:
        return 5
    elif x == 11 or x == 12:
        return 6

def two_month_2 (x):
    if x==12 or x==1:
        return 1
    elif x == 2 or x == 3:
        return 2
    elif x == 4 or x == 5:
        return 3
    elif x == 6 or x == 7:
        return 4
    elif x == 8 or x == 9:
        return 5
    elif x == 10 or x == 11:
        return 6
    
# generate dataset
fish_name = ['dojo']#
#,'kawamutsu','motsugo','oikawa','tamoroko'

for i in range(len(fish_name)):

    
    infomation = {'ave(5_tri)_accuracy':[None,None],'ave_trees_in_one_best_estimator':[None,None],'ave_depth_one_tree':[None,None],'ave_leaves_one_tree':[None,None],'ave_nodes_one_tree':[None,None]}
    df_info = pd.DataFrame(infomation)

    node_array = []
    leaves_array = []
    depths_array = []
    accuracy_array = []

    file_folder = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/季節未分類/府中用水/'
    file_folder1 = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/府中用水/灌漑期/'
    file_folder2 = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/府中用水/非灌漑期/'
    
    file_name = file_folder + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[i])
    file_name_1 = file_folder1 + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[i])
    file_name_2 = file_folder2 + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[i])
    data = pd.read_csv(file_name)
    data1 =pd.read_csv(file_name_1)
    data2 = pd.read_csv(file_name_2)
    #case of normal##########################################################
    data_1 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)
    df_shuffled1 = data_1.sample(frac=1, random_state=1).reset_index(drop=True)
    y = df_shuffled1['Fish'].values
    df1 = df_shuffled1.drop(['Fish'],axis= 1)
    X = df1.values
    
    data_2 = data2.drop(['ID','Time','Yr','CS','ST'], axis=1)
    data_3 = data2.drop(['ID','Time','Yr','CS','ST'], axis=1)
    df_shuffled1 = data_1.sample(frac=1, random_state=1).reset_index(drop=True)
    y = df_shuffled1['Fish'].values
    df1 = df_shuffled1.drop(['Fish'],axis= 1)
    X = df1.values

    sum_node_mon = 0
    sum_leaves_mon = 0
    sum_depth_mon = 0
    sum_accuracy_mon = 0
    tree_sum_month = []
    for randomstate in range(5):
        node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_mon = sum_node_mon + node
        sum_leaves_mon = sum_leaves_mon + branches
        sum_depth_mon = sum_depth_mon + depth
        sum_accuracy_mon = sum_accuracy_mon + acc
        tree_sum_month.append(tree_sum)
    
    #case of irri##########################################################
    """
    file_folder1 = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/府中用水/灌漑期/'
    file_name1 = file_folder1 + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[i])
    data1 = pd.read_csv(file_name1)

    data_1 = data1.drop(['ID','Time','Yr','CS','ST'], axis=1)
    df_shuffled1 = data_1.sample(frac=1, random_state=1).reset_index(drop=True)
    y = df_shuffled1['Fish'].values
    df1 = df_shuffled1.drop(['Fish'],axis= 1)
    X = df1.values
    
    
    sum_node_mon2 = 0
    sum_leaves_mon2 = 0
    sum_depth_mon2 = 0
    sum_accuracy_mon2 = 0
    tree_sum_month2 = []
    for randomstate in range(5):
        node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_mon2 = sum_node_mon2 + node
        sum_leaves_mon2 = sum_leaves_mon2 + branches
        sum_depth_mon2 = sum_depth_mon2 + depth
        sum_accuracy_mon2 = sum_accuracy_mon2 + acc
        tree_sum_month2.append(tree_sum)
    """
    #case of nonirri##########################################################
    """
    file_folder2 = 'C:/Users/TakasakiShion/Documents/用水路/データ関係-2/魚種PA/正規化後データ/灌漑期時期区分/府中用水/非灌漑期/'
    file_name2 = file_folder2 + 'Nomalization(WD~CONm)_{}.csv'.format(fish_name[i])
    data2 = pd.read_csv(file_name2)

    data_2 = data2.drop(['ID','Time','Yr','CS','ST'], axis=1)
    df_shuffled2 = data_2.sample(frac=1, random_state=1).reset_index(drop=True)
    y = df_shuffled2['Fish'].values
    df2 = df_shuffled2.drop(['Fish'],axis= 1)
    X = df2.values

    sum_node_mon1 = 0
    sum_leaves_mon1 = 0
    sum_depth_mon1 = 0
    sum_accuracy_mon1 = 0
    tree_sum_month1 = []
    for randomstate in range(5):
        node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_mon1 = sum_node_mon1 + node
        sum_leaves_mon1 = sum_leaves_mon1 + branches
        sum_depth_mon1 = sum_depth_mon1 + depth
        sum_accuracy_mon1 = sum_accuracy_mon1 + acc
        tree_sum_month1.append(tree_sum)
    
    """
    #case of 1- 2month-1##########################################################
    """
    data_1 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled1 = data_1.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled1['MON'] = df_shuffled1['MON'].apply(two_month_1)
    df_shuffled1['MON'] = df_shuffled1['MON']* -1

    y = df_shuffled1['Fish'].values
    df1 = df_shuffled1.drop(['Fish'],axis= 1)
    X = df1.values
    
    
    sum_node_1 = 0
    sum_leaves_1 = 0
    sum_depth_1 = 0
    sum_accuracy_1 = 0
    tree_sum_1 = []
    for randomstate in range(5):
        node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_1 = sum_node_1 + node
        sum_leaves_1 = sum_leaves_1 + branches
        sum_depth_1 = sum_depth_1 + depth
        sum_accuracy_1 = sum_accuracy_1 + acc
        tree_sum_1.append(tree_sum)

    #case of 2 - 2month-2######################################################
    
    data_2 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled2 = data_2.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled2['MON'] = df_shuffled2['MON'].apply(two_month_2)
    df_shuffled2['MON'] = df_shuffled2['MON']* -1

    y = df_shuffled2['Fish'].values
    df2 = df_shuffled2.drop(['Fish'],axis= 1)
    X = df2.values

    sum_node_2 = 0
    sum_leaves_2 = 0
    sum_depth_2 = 0
    sum_accuracy_2 = 0
    tree_sum_2 = []
    for randomstate in range(5):
        node, branches, depth, acc, tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_2 = sum_node_2 + node
        sum_leaves_2 = sum_leaves_2 + branches
        sum_depth_2 = sum_depth_2 + depth
        sum_accuracy_2 = sum_accuracy_2 + acc
        tree_sum_2.append(tree_sum)
    
    #case of 3 - 気象######################################################
    
    data_3 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled3 = data_3.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled3['MON'] = df_shuffled3['MON'].apply(season)
    df_shuffled3['MON'] = df_shuffled3['MON']* -1

    y = df_shuffled3['Fish'].values
    df3 = df_shuffled3.drop(['Fish'],axis= 1)
    X = df3.values

    sum_node_3 = 0
    sum_leaves_3 = 0
    sum_depth_3 = 0
    sum_accuracy_3 = 0
    tree_sum_3 = []
    for randomstate in range(5):
        node, branches, depth, acc, tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_3 = sum_node_3 + node
        sum_leaves_3 = sum_leaves_3 + branches
        sum_depth_3 = sum_depth_3 + depth
        sum_accuracy_3 = sum_accuracy_3 + acc
        tree_sum_3.append(tree_sum)
    
    #case of 4 - 旧暦######################################################
    
    data_4 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled4 = data_4.sample(frac=1, random_state=1).reset_index(drop=True)
    df_shuffled4['MON'] = df_shuffled4['MON'].apply(lunar_calendar)
    df_shuffled3['MON'] = df_shuffled3['MON']* -1

    y = df_shuffled4['Fish'].values
    df4 = df_shuffled4.drop(['Fish'],axis= 1)
    X = df4.values

    sum_node_4 = 0
    sum_leaves_4 = 0
    sum_depth_4 = 0
    sum_accuracy_4 = 0
    tree_sum_4 = []
    for randomstate in range(5):
        node, branches, depth, acc, tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_4 = sum_node_4 + node
        sum_leaves_4 = sum_leaves_4 + branches
        sum_depth_4 = sum_depth_4 + depth
        sum_accuracy_4 = sum_accuracy_4 + acc
        tree_sum_4.append(tree_sum)

    #case of 5 - sin-cos-clo######################################################
    
    data_5 = data.drop(['ID','Time','Yr','CS','ST'], axis=1)

    df_shuffled5 = data_5.sample(frac=1, random_state=1).reset_index(drop=True)

    df_shuffled5['SIN'] = df_shuffled5['MON'].apply(sin_clo)
    df_shuffled5['COS'] = df_shuffled5['MON'].apply(cos_clo)
    columns = ['COS'] + [col for col in df_shuffled5.columns if col != 'COS']
    df_shuffled5 = df_shuffled5[columns]
    columns = ['SIN'] + [col for col in df_shuffled5.columns if col != 'SIN']
    df_shuffled5 = df_shuffled5[columns]
    #df_shuffled3['MON'] = df_shuffled3['MON']* -1

    y = df_shuffled5['Fish'].values
    df5 = df_shuffled5.drop(['Fish'],axis= 1)
    X = df5.values

    sum_node_5 = 0
    sum_leaves_5 = 0
    sum_depth_5 = 0
    sum_accuracy_5 = 0
    tree_sum_5 = []
    for randomstate in range(5):
        node, branches, depth, acc, tree_sum = optuna_RandomForest(X,y,randomstate)
        sum_node_5 = sum_node_5 + node
        sum_leaves_5 = sum_leaves_5 + branches
        sum_depth_5 = sum_depth_5 + depth
        sum_accuracy_5 = sum_accuracy_5 + acc
        tree_sum_5.append(tree_sum)
    
    """
    

    #最良個体識別器の平均誤識別率と平均決定木数、最良個体の決定木１つあたりの統計量
    df_info.at[0,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_mon2/5
    df_info.at[1,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_mon1/5
    #df_info.at[2,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_3/5
    #df_info.at[3,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_4/5
    #df_info.at[4,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_5/5
    #df_info.at[5,'ave(5_tri)_accuracy'] = 1 - sum_accuracy_6/5

    df_info.at[0,'ave_trees_in_one_best_estimator'] = sum(tree_sum_month2)/5
    df_info.at[1,'ave_trees_in_one_best_estimator'] = sum(tree_sum_month1)/5
    #df_info.at[2,'ave_trees_in_one_best_estimator'] = sum(tree_sum_3)/5
    #df_info.at[3,'ave_trees_in_one_best_estimator'] = sum(tree_sum_4)/5
    #df_info.at[4,'ave_trees_in_one_best_estimator'] = sum(tree_sum_5)/5
    #df_info.at[5,'ave_trees_in_one_best_estimator'] = sum(tree_sum_6)/5

    df_info.at[0,'ave_depth_one_tree'] = sum_depth_mon2/5
    df_info.at[1,'ave_depth_one_tree'] = sum_depth_mon1/5
    #df_info.at[2,'ave_depth_one_tree'] = sum_depth_3/5
    #df_info.at[3,'ave_depth_one_tree'] = sum_depth_4/5
    #df_info.at[4,'ave_depth_one_tree'] = sum_depth_5/5
    #df_info.at[5,'ave_depth_one_tree'] = sum_depth_6/5

    df_info.at[0,'ave_leaves_one_tree'] = sum_leaves_mon2/5
    df_info.at[1,'ave_leaves_one_tree'] = sum_leaves_mon1/5
    #df_info.at[2,'ave_leaves_one_tree'] = sum_leaves_3/5
    #df_info.at[3,'ave_leaves_one_tree'] = sum_leaves_4/5
    #df_info.at[4,'ave_leaves_one_tree'] = sum_leaves_5/5
    #df_info.at[5,'ave_leaves_one_tree'] = sum_leaves_6/5

    df_info.at[0,'ave_nodes_one_tree'] = sum_node_mon2/5
    df_info.at[1,'ave_nodes_one_tree'] = sum_node_mon1/5
    #df_info.at[2,'ave_nodes_one_tree'] = sum_node_3/5
    #df_info.at[3,'ave_nodes_one_tree'] = sum_node_4/5
    #df_info.at[4,'ave_nodes_one_tree'] = sum_node_5/5
    #df_info.at[5,'ave_nodes_one_tree'] = sum_node_6/5

    
    name = ['irrigation','nonirrigation']
    df_info.index = name
    df_info.to_csv('c:/Users/TakasakiShion/Documents/用水路/preparetion/目的関数変更/optuna_RF_{}.csv'.format(fish_name[i]),index=True)

#一つ当たりの深さ、葉の数、枝数の平均
#決定木の個数が知りたい
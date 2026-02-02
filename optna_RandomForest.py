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
def transform_mon_value_irri_4(x):
    if x == 1 or x == 2  or x == 3 :
        return 1
    elif x == 4 or x == 5 or x == 6 :
        return 2
    elif x == 7 or x == 8 or x == 9 :
        return 3
    elif x == 10 or x == 11 or x == 12 :
        return 4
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
fish_name = ['dojo_CS5','kawamutsu_CS5','motsugo_CS5','oikawa_CS5','tamoroko_CS5']#
#,'kawamutsu','motsugo','oikawa','tamoroko'
accuracy = [[None,None,None],[None,None,None],[None,None,None],[None,None,None],[None,None,None]]

for i in range(len(fish_name)):

    file_name = f'C:/Users/TakasakiShion/Documents/用水路/データ関係-3/CSを区別したデータセット（正規化済）/府中用水/{fish_name[i]}.csv'
    
    data = pd.read_csv(file_name)
    data_1 = data.drop(['Time','Yr','CS','ST'], axis=1)
    #case of normal##########################################################
    df_shuffled = data_1.sample(frac=1, random_state=1).reset_index(drop=True)
    y = df_shuffled['Fish'].values
    df = df_shuffled.drop(['Fish'],axis= 1)
    
    for j in range(3):
        Accuracy_sum = 0
        if j == 0:
            X = df.values #12分割
            for randomstate in range(5):
                node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
                Accuracy_sum = Accuracy_sum + acc
            accuracy[i][j] = Accuracy_sum / 5
        elif j == 1:
            df['MON'] = df['MON'].apply(transform_mon_value_irri_4) #4分割
            X = df.values
            for randomstate in range(5):
                node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
                Accuracy_sum = Accuracy_sum + acc
            accuracy[i][j] = Accuracy_sum / 5
        elif j == 2:
            df['MON'] = df['MON'].apply(transform_mon_value_irri) #2分割
            X = df.values
            for randomstate in range(5):
                node, branches, depth, acc,tree_sum = optuna_RandomForest(X,y,randomstate)
                Accuracy_sum = Accuracy_sum + acc
            accuracy[i][j] = Accuracy_sum / 5
df_info = pd.DataFrame(accuracy,index=fish_name,columns=['12Category','4Category','2Category'])
df_info.to_csv('c:/Users/TakasakiShion/Documents/用水路/ISEM_additional/optuna_RF_category.csv',index=True)
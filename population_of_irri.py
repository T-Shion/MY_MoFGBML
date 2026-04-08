# -*- coding: utf-8 -*-
"""
Created on Tue Dec 21 15:35:00 2021

@author: konishi
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import csv
from collections import defaultdict
from collections import Counter


def a (folder,color,Dataset):
    def SummaryOneTrial(Dataset, trial):
        
        df_results = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        RuleNumList = list(df_results['NR'])
        TraErrorList = list(df_results['train'])
        TstErrorList = list(df_results['test'])

        return {"ruleNum" : RuleNumList, "TraError" : TraErrorList, "TstError" : TstErrorList}

    # make trial number cc = {1,...,5}
    trial = [str(1) + str(cc) for cc in range(1,6,1)]

    results = list(map(lambda x : SummaryOneTrial(Dataset, x), trial))

    ruleNum = [results[trial]["ruleNum"] for trial in range(len(results))]

    TraError = [results[trial]["TraError"] for trial in range(len(results))]

    TstError = [results[trial]["TstError"] for trial in range(len(results))]

    rN=np.array(ruleNum)
    er_tra=np.array(TraError)
    er_tst=np.array(TstError)

    for i in range(len(rN)):
        for j in range(len(rN[i])):
            sum1=0
            sum2=0
            sum3=0
            for k in reversed(range(len(rN[i]))):
            
                if rN[i][j]==rN[i][k]:
                    sum1+=1
                    sum2+=er_tra[i][k]
                    sum3+=er_tst[i][k]
            if sum1!=0:
                ave1=sum2/sum1
                ave2=sum3/sum1
        
            for k in reversed(range(len(rN[i]))):
            
                if rN[i][j]==rN[i][k]:
                    er_tra[i][j]=ave1
                    er_tra[i][k]=ave1
                    er_tst[i][j]=ave2
                    er_tst[i][k]=ave2

    rNmax=max([max(x) for x in rN])+1

    rNmax=round(rNmax)
    temp_rN=[0]*rNmax
    temp_tra=[0]*rNmax
    temp_tst=[0]*rNmax
    
    for i in range(len(rN)):
        for j in range(rNmax):
            if j in rN[i]:
                temp_rN[j]+=1
                temp_r=[0]*rNmax
                temp_tr=[0]*rNmax
                temp_ts=[0]*rNmax
                for k in range(len(rN[i])):
                    if rN[i][k]==j:
                        temp_r[j]+=1
                        temp_tr[j]+=er_tra[i][k]
                        temp_ts[j]+=er_tst[i][k]
                if temp_r[j]!=0:
                    temp_tra[j]+=temp_tr[j]/temp_r[j]
                    temp_tst[j]+=temp_ts[j]/temp_r[j]

    for j in range(rNmax):
        if temp_rN[j]!=0:
            temp_tra[j]=temp_tra[j]/temp_rN[j]
            temp_tst[j]=temp_tst[j]/temp_rN[j]


    rN1 = [x *addFontSize for x in temp_rN]
    x1 = np.arange(rNmax)
    er_tra1=temp_tra
    er_tst1=temp_tst

    x1=np.ma.masked_where(x1<numberofclasses,x1)

    alpha = 0.7
    plt.scatter(x1,er_tra1,color=color,s=rN1,edgecolors="black", alpha= alpha)

def aa (folder,color):
    def SummaryOneTrial(Dataset, trial):
        
        df_results = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        RuleNumList = list(df_results['NR'])
        TraErrorList = list(df_results['train'])
        TstErrorList = list(df_results['test'])

        return {"ruleNum" : RuleNumList, "TraError" : TraErrorList, "TstError" : TstErrorList}

    # make trial number cc = {1,...,5}
    trial = [str(1) + str(cc) for cc in range(1,6,1)]

    results = list(map(lambda x : SummaryOneTrial(Dataset, x), trial))

    ruleNum = [results[trial]["ruleNum"] for trial in range(len(results))]

    TraError = [results[trial]["TraError"] for trial in range(len(results))]

    TstError = [results[trial]["TstError"] for trial in range(len(results))]

    rN=np.array(ruleNum)
    er_tra=np.array(TraError)
    er_tst=np.array(TstError)

    for i in range(len(rN)):
        for j in range(len(rN[i])):
            sum1=0
            sum2=0
            sum3=0
            for k in reversed(range(len(rN[i]))):
            
                if rN[i][j]==rN[i][k]:
                    sum1+=1
                    sum2+=er_tra[i][k]
                    sum3+=er_tst[i][k]
            if sum1!=0:
                ave1=sum2/sum1
                ave2=sum3/sum1
        
            for k in reversed(range(len(rN[i]))):
            
                if rN[i][j]==rN[i][k]:
                    er_tra[i][j]=ave1
                    er_tra[i][k]=ave1
                    er_tst[i][j]=ave2
                    er_tst[i][k]=ave2

    rNmax=max([max(x) for x in rN])+1

    rNmax=round(rNmax)
                
    temp_rN=[0]*rNmax
    temp_tra=[0]*rNmax
    temp_tst=[0]*rNmax
    
    for i in range(len(rN)):
        for j in range(rNmax):
            if j in rN[i]:
                temp_rN[j]+=1
                temp_r=[0]*rNmax
                temp_tr=[0]*rNmax
                temp_ts=[0]*rNmax
                for k in range(len(rN[i])):
                    if rN[i][k]==j:
                        temp_r[j]+=1
                        temp_tr[j]+=er_tra[i][k]
                        temp_ts[j]+=er_tst[i][k]
                if temp_r[j]!=0:
                    temp_tra[j]+=temp_tr[j]/temp_r[j]
                    temp_tst[j]+=temp_ts[j]/temp_r[j]

    for j in range(rNmax):
        if temp_rN[j]!=0:
            temp_tra[j]=temp_tra[j]/temp_rN[j]
            temp_tst[j]=temp_tst[j]/temp_rN[j]


    rN1 = [x *addFontSize for x in temp_rN]
    x1 = np.arange(rNmax)
    er_tra1=temp_tra
    er_tst1=temp_tst

    x1=np.ma.masked_where(x1<numberofclasses,x1)

    alpha = 0.7
    plt.scatter(x1,er_tst1,color=color,s=rN1,edgecolors="black", alpha= alpha)

#if Dataset =='nigoi' or Dataset =='sugomoroko' or Dataset =='shima.dojo' or Dataset =='kokuchi.bass' or Dataset =='ayu' or Dataset =='mugitsuku':
    None

#5個まるごと出力
def plot_accuracy_pair_distribution(folder, color, Dataset):
    def SummaryOneTrial(trial):
        df = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        tra_acc = df['train']
        tst_acc = df['NR']
        # 丸めてペアに
        unique_pairs = set((tra, tst) for tra, tst in zip(tra_acc, tst_acc))
        return list(unique_pairs)
    
    def SummaryOneTrial_all(trial):
        df = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        tra_acc = df['train']
        tst_acc = df['NR']
        original_results = [list(pair) for pair in zip(tra_acc, tst_acc)]
        return original_results

    # 試行番号リスト
    trial_ids = [str(1) + str(cc) for cc in range(1, 6)]

    # 試行ごとにユニークな識別率ペアを取得
    trial_results = [SummaryOneTrial(trial) for trial in trial_ids]
    original_results = [SummaryOneTrial_all(trial) for trial in trial_ids]
    trial_prime = [element for sublist in trial_results for element in sublist]
    original_prime = [element for sublist in original_results for element in sublist]

    # Aの各要素の出現回数をカウント
    count_A = Counter(tuple(x) for x in original_prime)
    # 結果を格納するリスト
    pair_count = []
    # 各要素について出現回数を取得
    for b in trial_prime:
        count = count_A.get(tuple(b), 0)
        pair_count.append(count)

    # プロット準備
    x = []
    y = []
    sizes = []
    for i in range(len(pair_count)):
        x.append(trial_prime[i][0])
        y.append(trial_prime[i][1])
        sizes.append(pair_count[i] * 20)  # 試行数ベースのサイズスケーリング
    # プロット
    plt.scatter(x, y, s=sizes, color=color, alpha=0.7, edgecolors='black')

#1試行のみを出力
def plot_accuracy_pair_distribution_sep(folder, color, tri):
    def SummaryOneTrial(trial):
        df = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        tra_acc = df['train']
        tst_acc = df['NR']
        # 丸めてペアに
        unique_pairs = set((tra,tst) for tra, tst in zip(tra_acc, tst_acc))
        original_results = [list(pair) for pair in zip(tra_acc, tst_acc)]
        return list(unique_pairs),original_results

    # 試行ごとにユニークな識別率ペアを取得
    trial_results,original_results = SummaryOneTrial(tri)

    # Aの各要素の出現回数をカウント
    count_A = Counter(tuple(x) for x in original_results)
    # 結果を格納するリスト
    pair_count = []
    # 各要素について出現回数を取得
    for b in trial_results:
        count = count_A.get(tuple(b), 0)
        pair_count.append(count)

    # プロット準備
    x = []
    y = []
    sizes = []
    for i in range(len(pair_count)):
        x.append(trial_results[i][0])
        y.append(trial_results[i][1])
        sizes.append(pair_count[i] * 30)  # 試行数ベースのサイズスケーリング

    # プロット
    plt.scatter(x, y, color=color, alpha=0.7, edgecolors='black', label = 'trial_{}'.format(int(tri) - 10))

plt.rc('font', family='Times New Roman')

fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko']#,'motsugo','oikawa','tamoroko'
fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko']
colors = ['r','b','y','g','c']
numberofclasses = 2

error_rate_min = [0.16,0.16,0.12,0.12,0.16]
error_rate_max = [0.28,0.32,0.26,0.28,0.36]
DecisionTree_accuracy = [0.765531914893617, 0.7876595744680851, 0.8272340425531916, 0.8148936170212766, 0.7748936170212766]

x_min = [0.24,0.18,0.14,0.16,0.22]
x_max = [0.38,0.28,0.28,0.30,0.36]
y_min = [0.16,0.20,0.00,0.04,0.06]
y_max = [0.36,0.30,0.16,0.26,0.22]

for num in range(len(fish_name)):

    #適切なデータセット名に変更
    #適切なデータセット名に変更
    Dataset_CS5 = fish_name[num] + '_CS5'
    Dataset_CS5_merge_riv = fish_name[num] + '_CS5_merge_riv'


    print(fish_name[num])
    
    #適切なパスに変更
    sep = "\\"
    
    #normal
    folder1 = 'C:\\Users\\TakasakiShion\\Documents\\用水路\\目的関数変更\\results\\irri_nonirri\\rule10\\' +  Dataset_CS5 + sep + Dataset_CS5 +  sep 
    folder2 = 'C:\\Users\\TakasakiShion\\Documents\\用水路\\目的関数変更\\results\\merge_river\\rule10_900000\\' +  Dataset_CS5_merge_riv + sep + Dataset_CS5_merge_riv +  sep 

    
    #適切なパスに変更
    sep = "\\"
    
    
    #RandomForest
    # rf = pd.read_csv('C:\\Users\\TakasakiShion\\Documents\\用水路\\preparetion\\目的関数変更\\RandomForest\\sep_irri\\optuna_RF_{}.csv'.format(fish_name[num]))
    addFontSize = 15
    #５試行全て同じにプロット
    #plot_accuracy_pair_distribution(folder1, "b", Dataset_normal)
    #５試行別々でプロット
    #plot_accuracy_pair_distribution_sep(folder1, colors[1], str(11+1))
    #"""
    for i in range(5):
        print(str(11+i))
        plot_accuracy_pair_distribution_sep(folder2, colors[i], str(11+i))
    #"""

    plt.xlabel('Error Rate (Futyu)',fontsize=17)# Fuchuyosui -> Non-Irrigation
    plt.ylabel('Error Rate (Yagawa)',fontsize=17)# Yagawa -> Irrigation
    plt.tight_layout(pad=1.5)
    #ランダムフォレストの誤識別率
    #plt.axvline(rf['ave(5_tri)_accuracy'][0])
    #plt.axhline(rf['ave(5_tri)_accuracy'][1])
    #plt.scatter(rf['ave(5_tri)_accuracy'][0],rf['ave(5_tri)_accuracy'][1],color='r', edgecolors='black')

    #適切な保存方法に変更
    #plt.savefig('C:\\Users\\TakasakiShion\\Documents\\用水路\\iFuzzy2024-2\\図表\\2month\\gragh_{}.png'.format(fish_name[num]))
    plt.xticks([0,0.02,0.04,0.06,0.08,0.10,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.40,0.42, 0.44],fontsize=17)
    #適切な範囲に変更
    plt.yticks([0,0.02,0.04,0.06,0.08,0.10,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.40,0.42, 0.44],fontsize=17)
    #plt.title('test data',fontsize=28,fontname="MS Gothic")
    #plt.legend(fontsize=16)
    #適切な範囲に変更
    plt.xlim(x_min[num],x_max[num])
    plt.ylim(y_min[num],y_max[num])
    plt.grid()
    plt.savefig(f'C:\\Users\\TakasakiShion\\Documents\\用水路\\目的関数変更\\Figure\\merge_rive\\rule10_900000\\{fish_name[num]}.png', dpi = 400)
    plt.close()

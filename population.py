# -*- coding: utf-8 -*-
"""
Created on Tue Dec 21 15:35:00 2021

@author: konishi
"""

from nt import umask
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
    trial = [str(1) + str(cc) for cc in range(1,12,1)]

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

def a_single_trial_train(folder, color, Dataset, target_trial):
    def SummaryOneTrial(Dataset, trial):
        
        df_results = pd.read_csv(folder + 'trial' + str(trial) + sep + 'results.csv')
        RuleNumList = list(df_results['NR'])
        TraErrorList = list(df_results['train'])
        TstErrorList = list(df_results['test'])

        return {"ruleNum" : RuleNumList, "TraError" : TraErrorList, "TstError" : TstErrorList}

    results = [SummaryOneTrial(Dataset, target_trial)]

    ruleNum = [results[0]["ruleNum"]]

    TraError = [results[0]["TraError"]]

    TstError = [results[0]["TstError"]]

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


    # 1試行のみだとカウントが少なく点が小さくなるため、少し大きくする（例：5倍）
    rN1 = [x * addFontSize * 5 for x in temp_rN]
    x1 = np.arange(rNmax)
    er_tra1=temp_tra
    er_tst1=temp_tst

    x1=np.ma.masked_where(x1<numberofclasses,x1)

    alpha = 0.7
    plt.scatter(x1,er_tra1,color=color,s=rN1,edgecolors="black", alpha= alpha)

def aa (folder,color,Dataset):
    def SummaryOneTrial(Dataset, trial):
        
        df_results = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        RuleNumList = list(df_results['NR'])
        TraErrorList = list(df_results['train'])
        TstErrorList = list(df_results['test'])

        return {"ruleNum" : RuleNumList, "TraError" : TraErrorList, "TstError" : TstErrorList}

    # make trial number cc = {1,...,5}
    trial = [str(1) + str(cc) for cc in range(1,12,1)]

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
def a_single_trial_tst(folder, color, Dataset, target_trial):
    def SummaryOneTrial(Dataset, trial):
        
        df_results = pd.read_csv(folder + 'trial' + str(trial) + sep + 'results.csv')
        RuleNumList = list(df_results['NR'])
        TraErrorList = list(df_results['train'])
        TstErrorList = list(df_results['test'])

        return {"ruleNum" : RuleNumList, "TraError" : TraErrorList, "TstError" : TstErrorList}

    results = [SummaryOneTrial(Dataset, target_trial)]

    ruleNum = [results[0]["ruleNum"]]

    TraError = [results[0]["TraError"]]

    TstError = [results[0]["TstError"]]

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

    # 1試行のみだとカウントが少なく点が小さくなるため、少し大きくする（例：5倍）
    rN1 = [x * addFontSize * 5 for x in temp_rN]
    x1 = np.arange(rNmax)
    er_tra1=temp_tra
    er_tst1=temp_tst

    x1=np.ma.masked_where(x1<numberofclasses,x1)

    alpha = 0.7
    plt.scatter(x1,er_tst1,color=color,s=rN1,edgecolors="black", alpha= alpha)

#if Dataset =='nigoi' or Dataset =='sugomoroko' or Dataset =='shima.dojo' or Dataset =='kokuchi.bass' or Dataset =='ayu' or Dataset =='mugitsuku':
    None
  
def plot_accuracy_pair_distribution(folder, color, Dataset):
    def SummaryOneTrial(trial):
        df = pd.read_csv(folder + 'trial' + trial + sep + 'results.csv')
        tra_acc = df['train']
        tst_acc = df['NR']
        # 丸めてペアに
        unique_pairs = set((round(tra, 3), round(tst, 3)) for tra, tst in zip(tra_acc, tst_acc))
        return unique_pairs

    # 試行番号リスト
    trial_ids = [str(1) + str(cc) for cc in range(1, 6)]

    # 試行ごとにユニークな識別率ペアを取得
    trial_results = [SummaryOneTrial(trial) for trial in trial_ids]

    # 組み合わせの出現試行数をカウント
    pair_count = defaultdict(int)
    for trial_set in trial_results:
        for pair in trial_set:
            pair_count[pair] += 1  # 試行ごとに一度だけカウントされる

    # プロット準備
    x = []
    y = []
    sizes = []
    for (tra_acc, tst_acc), count in pair_count.items():
        x.append(tra_acc)
        y.append(tst_acc)
        sizes.append(count * 60)  # 試行数ベースのサイズスケーリング

    # プロット
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y, s=sizes, color=color, alpha=0.7, edgecolors='black')

#1試行のみを出力



fish_name = ['dojo','kawamutsu']#,'motsugo','oikawa','tamoroko','oikawa','tamoroko'
# fish_name = []#,'motsugo','oikawa','tamoroko','oikawa','tamoroko'


numberofclasses = 2

rule_num = [45,25,25,25,30]
error_rate_min = [0.12,0.14,0.12,0.12,0.16]
error_rate_max = [0.36,0.26,0.24,0.22,0.34]
error_rate_min_tst = [0.20,0.10,0.14,0.14,0.22]
error_rate_max_tst = [0.44,0.28,0.24,0.22,0.34]

error_rate_min = [[0.04, 0.08, 0.06, 0.14, 0.14, 0.10, 0.06, 0.06, 0.16, 0.16, 0.14, 0.12],[],[],[],[]]
error_rate_max = [[0.40, 0.34, 0.36, 0.36, 0.36, 0.36, 0.40, 0.36, 0.48, 0.34, 0.36, 0.36],[],[],[],[]]
error_rate_min_tst = [[0.24, 0.20, 0.20, 0.22, 0.34, 0.22, 0.18, 0.12, 0.20, 0.22, 0.22, 0.20],[],[],[],[]]
error_rate_max_tst = [[0.50, 0.40, 0.40, 0.34, 0.46, 0.50, 0.42, 0.34, 0.40, 0.48, 0.42, 0.44],[],[],[],[]]

DecisionTree_accuracy = [0.765531914893617, 0.7876595744680851, 0.8272340425531916, 0.8148936170212766, 0.7748936170212766]


for num in range(len(fish_name)):
    #適切な範囲に変更
    plt.xticks([numberofclasses,5,10,15,20,25,30,35,40,45,50,55,60],fontsize=16)
    # plt.xticks([0,0.05,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.40],fontsize=16)
    #適切な範囲に変更
    plt.yticks([0,0.04,0.06,0.08,0.10,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.40, 0.42, 0.44],fontsize=16)
    #plt.title('test data',fontsize=28,fontname="MS Gothic")
    #plt.legend(fontsize=16)
    plt.grid(True)  # グリッド線を表示

    #適切な範囲に変更
    plt.xlim(0,rule_num[num])
    # # plt.xlim(error_rate_min[num],error_rate_max[num])
    # plt.ylim(error_rate_min[num],error_rate_max[num])

    #適切なデータセット名に変更
    Dataset_normal = fish_name[num] + '(normal)'

    Dataset_mean = fish_name[num] + '_mean'
    Dataset_CS5 = fish_name[num] + '_CS5'

    print(fish_name[num])
    
    #適切なパスに変更
    sep = "\\"
    folders_5trial = [
        #0_mean_12Months_Categorical
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_12MonthCategorical\\' + Dataset_mean + sep + Dataset_mean +  sep,
        #1_CS5_12Months_Categorical
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_12MonthCategorical\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
        #2_mean_12Months_FuzzyMembership
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_12FuzzyMembershipFunction\\' + Dataset_mean + sep + Dataset_mean +  sep,
        #3_CS5_12Months_FuzzyMembership
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_12FuzzyMembershipFunction\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,

        #4_mean_2FuzzyMembershipFunction_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_2FuzzyMembershipFunction_Irrigation\\' + Dataset_mean + sep + Dataset_mean +  sep,
        #5_CS5_2FuzzyMembershipFunction_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_2FuzzyMembershipFunction_Irrigation\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
        #6_mean_2MonthCategorical_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_2MonthCategorical\\' + Dataset_mean  + sep + Dataset_mean  +  sep,
        #7_CS5_2MonthCategorical_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_2MonthCategorical\\' + Dataset_CS5  + sep + Dataset_CS5  +  sep,

        #8_mean_4FuzzyMembershipFunction_Irrigation_No1
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4FuzzyMembershipFunction_Irrigation_No1\\' + Dataset_mean + sep + Dataset_mean +  sep,
        #9_CS5_4FuzzyMembershipFunction_Irrigation_No1  
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4FuzzyMembershipFunction_Irrigation_No1\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
        #10_mean_4FuzzyMembershipFunction_Irrigation_No2
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4FuzzyMembershipFunction_Irrigation_No2\\' + Dataset_mean + sep + Dataset_mean +  sep,
        #11_CS5_4FuzzyMembershipFunction_Irrigation_No2
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4FuzzyMembershipFunction_Irrigation_No2\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
        #12_mean_4MonthCategorical_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4MonthCategorical\\' + Dataset_mean  + sep + Dataset_mean  +  sep,
        #13_CS5_4MonthCategorical_Irrigation
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_4MonthCategorical\\' + Dataset_CS5  + sep + Dataset_CS5  +  sep,

        #14_mean_Time_Categorical
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_Time_Categorical\\' + Dataset_mean + '_Categorical' + sep + Dataset_mean +'_Categorical'+  sep,
        #15_CS5_Time_Categorical
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_Time_Categorical\\' + Dataset_CS5 + '_Categorical' + sep + Dataset_CS5 +'_Categorical'+  sep,
        
        #16_mean_6MonthCategorical_odd
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_6MonthCategorical_Odd\\' + Dataset_CS5+ sep + Dataset_CS5 +  sep,
        #17_CS5_6MonthCategorical_even
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_6MonthCategorical_Even\\' + Dataset_CS5 + sep + Dataset_CS5  +  sep,

        #17_CS5_6FuzzyMembershipFunction_Irrigation_Odd
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_6FuzzyMembershipFunction_Irrigation_Odd\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
        #18_CS5_6FuzzyMembershipFunction_Irrigation_Even
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_6FuzzyMembershipFunction_Irrigation_Even\\' + Dataset_CS5 + sep + Dataset_CS5 +  sep,
    ]
    folders_CV = [
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_12MonthCategorical\\' + fish_name[num] + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_12FuzzyMembershipFunction\\' + fish_name[num] + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_2MonthCategorical\\' + fish_name[num]  + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_2FuzzyMembershipFunction_Irrigation\\' + fish_name[num] + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_4MonthCategorical\\' + fish_name[num]  + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_4FuzzyMembershipFunction_Irrigation_No1\\' + fish_name[num] + sep + fish_name[num] +  sep,
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\ISEM_additional\\results_CV_4FuzzyMembershipFunction_Irrigation_No2\\' + fish_name[num] + sep + fish_name[num] +  sep,
        
    ]
    folders_MON_CV = [
        'C:\\Users\\TakasakiShion\\Documents\\用水路\\FSS_2026\\RESULT\\' + fish_name[num] + sep + fish_name[num] +  sep,
    ]
    #min
    #normal
    rf = pd.read_csv(f'c:/Users/TakasakiShion/Documents/用水路/FSS_2026/RESULT_RandomForest/{fish_name[num]}_CV_Results.csv',index_col=0)

    addFontSize = 20
        # a(folders_5trial[16],"r",fish_name[num])#Categorical
    # a(folders_5trial[17],"b",fish_name[num])#Categorical
    # a(folders_5trial[18],"g",fish_name[num])#Categorical
    # a(folders_5trial[19],"y",fish_name[num])#Categorical

    #a(folders_MON_CV[0], "r", fish_name[num])
    #plt.axhline(rf.iloc[12, 0], color = "r") # 平均の学習データ誤識別率
    #aa(folders_MON_CV[0], "r", fish_name[num])
    #plt.axhline(rf.iloc[12, 1], color = "r") # 平均のテストデータ誤識別率

    for mon in range(1, 13):
        if mon == 1:
            month = 11
        if mon == 2:
            month = 12
        if mon== 3:
            month == 13
        if mon== 4:
            month = 14
        if mon== 5:
            month = 15        
        if mon== 6:
            month = 16
        if mon== 7:
            month = 17
        if mon== 8:
            month = 18
        if mon== 9:
            month = 19
        if mon== 10:
            month = 110
        if mon== 11:
            month = 111
        if mon == 12:
            month = 112
        
        print(mon)
        print(month)
        # a_single_trial_train(folders_MON_CV[0], "r",fish_name[num], month)
        # plt.axhline(rf.iloc[mon, 0], color = "r") # 各月のテストデータ誤識別率
        a_single_trial_tst(folders_MON_CV[0], "r", fish_name[num], month)
        plt.axhline(rf.iloc[mon, 1], color = "r") # 各月のテストデータ誤識別率

        plt.xticks([numberofclasses,5,10,15,20,25,30,35,40,45,50,55,60],fontsize=16)
        plt.yticks([0,0.04,0.06,0.08,0.10,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.40, 0.42, 0.44, 0.46, 0.48, 0.50],fontsize=16)
        plt.xlim(0,rule_num[num])
        # plt.xlim(error_rate_min[num],error_rate_max[num])
        plt.ylim(error_rate_min_tst[num][mon -1],error_rate_max_tst[num][mon -1])
        plt.grid(True)  # グリッド線を表示

        plt.xlabel('Number of Rules',fontsize=20)
        plt.ylabel('Error Rate',fontsize=20)
        plt.tight_layout()
        #ランダムフォレストの誤識別率
        #normal
        #plt.axhline(1 - rf.iloc[num, 2],color = "r")

        

        # plt.axhline(rf.iloc[mon, 1], color = "r") # 各月のテストデータ誤識別率

        plt.savefig(f'C:\\Users\\TakasakiShion\\Documents\\用水路\\FSS_2026\\RESULT_FIGURE\\{fish_name[num]}\\{mon}_tst.png')
        plt.close()
"""

fish_name = ['kawamutsu(共線性patern1)','kawamutsu(共線性patern2)']

rf = [0.2455319,0.191063,0.281276,0.1944680]
rf = [0.19574,0.19276]
numberofclasses = 2
sep = '\\'

for fishnum in range (2):

    #適切な範囲に変更
    plt.xticks([numberofclasses,5,10,15,20,25,30,35,40,45,50,55])
    #適切な範囲に変更
    plt.yticks([0,0.05,0.1,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.30,0.32,0.34])
    #plt.title('test data',fontsize=28,fontname="MS Gothic")
    #plt.legend(fontsize=16)
    plt.grid()
    #適切な範囲に変更
    plt.xlim(0,35)
    plt.ylim(0.16,0.34)

    Dataset = fish_name[fishnum]
    #属性選択
    folder1 = 'C:\\Users\\TakasakiShion\\Documents\\用水路\\FSS_2024\\results\\Nomalization_{}'.format(Dataset)+ sep + 'Nomalization_' + Dataset+  sep
    
    #完全な方
    folder2 = 'C:\\Users\\TakasakiShion\\Documents\\用水路\\FSS_2024\\results\\Nomalization_{}'.format('kawamutsu')+ sep + 'Nomalization_kawamutsu' +  sep

    addFontSize = 24
    a(folder1,"r")
    a(folder2,"b")
    plt.axhline(rf[fishnum],color = "r")
    plt.axhline(0.196595,color = "b")
    plt.tick_params(labelsize=24)
    plt.xlabel('Number of Rules',fontsize=20)
    plt.ylabel('Error Rate',fontsize=20)
    plt.tight_layout()
    #ランダムフォレストの誤識別率
    #plt.axhline(rf_1.iloc[num,1],color = "r")
    #plt.axhline(rf_2.iloc[num,1],color = "b")
    plt.savefig('C:\\Users\\TakasakiShion\\Documents\\用水路\\FSS_2024\\fig\\{}'.format(Dataset))
    

    plt.show()
"""

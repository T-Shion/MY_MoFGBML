# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 01:04:14 2022

@author: kawano
"""

import subprocess
from concurrent.futures import ThreadPoolExecutor

"""
def detection_async(_request):
    
    result = subprocess.run(["Java", "-jar",
                             _request["jarFile"],
                             _request["dataset"],
                             _request["algroithmID"],
                             _request["experimentID"],
                             _request["parallelCores"],
                             _request["trainFile"],
                             _request["testFile"]])
    
    return result
"""

def detection_async(_request):
    
    result = subprocess.run(["Java", "-Xms1g", "-Xmx8g", "-jar",
                             _request["jarFile"],
                             _request["dataset"],
                             _request["algroithmID"],
                             _request["experimentID"],
                             _request["parallelCores"],
                             _request["trainFile"],
                             _request["testFile"]])
    
    return result

def detection_async_parallel(_requests):
    
    results = []
    
    with ThreadPoolExecutor() as executor:
        
        for result in executor.map(detection_async, _requests):
            
            results.append(result)
            
    return results


#今－
#fish_name = ["aburahaya","ayu","dojo","funa","hotoke.dojo","kamatsuka","kawamutsu","koi","kokuchi.bass","medaka","motsugo","mugitsuku","namazu","nigoi","oikawa","shima.dojo","sugomoroko","takahaya","tamoroko","yoshinobori"]
#fish_name = ['dojo']
#fish_name = ['nigoi','sugomoroko','shima.dojo','kokuchi.bass','ayu','mugitsuku']
#Attribute = ['CONm','LGm','VEGm','SGm','MGm','SCm','Vcs','Vm','WD','Q','CONm','A','Manning','Dm']
#Attribute = ['CONmLGmMGmSGmSCmVEGmManning','CONmLGmMGmSGmSCmVEGmManningVcs','CONmLGmMGmSGmSCmVEGmManningVcsVm','CONmLGmMGmSGmSCmVEGmManningVcsVmQ','CONmLGmMGmSGmSCmVEGmManningVcsVmQMON','CONmLGmMGmSGmSCmVEGmManningVcsVmQMONA','CONmLGmMGmSGmSCmVEGmManningVcsVmQMONADm']

#Attribute = ['CONmLGmMGmSGmSCmVEGmManningVcsVmQMONADm']

#属性削除したやつの1段階MoFGBMLの実行中
#fish_name = ['dojo','kawamutsu','motsugo','oikawa','tamoroko','dojo(no_month)','kawamutsu(no_month)','motsugo(no_month)','oikawa(no_month)','tamoroko(no_month)']
#fish_name = ['kawamutsu(lower)','kawamutsu(upper)','kawamutsu(RF_upper)']
#fish_name = ['kawamutsu(共線性patern1)','kawamutsu(共線性patern2)']
fish_name = ['kawamutsu(shortnote_nomal)','motsugo(shortnote_nomal)','tamoroko(shortnote_nomal)','oikawa(shortnote_nomal)','dojo(shortnote_nomal)','kawamutsu(shortnote_相関関係)','motsugo(shortnote_相関関係)','tamoroko(shortnote_相関関係)','oikawa(shortnote_相関関係)','dojo(shortnote_相関関係)']
    
for j in range(len(fish_name)):

    if __name__ == "__main__":
        
        Dataset = "Nomalization_" + fish_name[j]

        requests = [{"trial" : f"{1}_{i+1}",
                    "dataset" : Dataset, 
                    "jarFile" : "target\\MoFGBML-23.0.0-SNAPSHOT-Basic3.jar", 
                    "algroithmID" : f"Basic\\{Dataset}",
                    "parallelCores" : "3",
                    "experimentID" : f"trial{1}{i+1}",
                    "trainFile" : f"dataset\\{Dataset}_cal_{1}_{i+1}.dat",
                    "testFile" : f"dataset\\{Dataset}_val_{1}_{i+1}.dat"} \
                    #for i in range(1,1,1)]
                    for i in range(1)]
        
        for result in detection_async_parallel(requests):
            
            print(result)
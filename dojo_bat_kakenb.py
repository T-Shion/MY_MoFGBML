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

fish_name = ['kawamutsu(shortnote_相関関係)','motsugo(shortnote_相関関係)','tamoroko(shortnote_相関関係)','oikawa(shortnote_相関関係)','dojo(shortnote_相関関係)']

for j in range(len(fish_name)):

    if __name__ == "__main__":
        
        Dataset = "Nomalization_" + fish_name[j]

        requests = [{"trial" : f"{1}_{i+1}",
                    "dataset" : Dataset, 
                    "jarFile" : "target\\MoFGBML-23.0.0-SNAPSHOT-Basic3.jar", 
                    "algroithmID" : f"Basic\\{Dataset}",
                    "parallelCores" : "50",
                    "experimentID" : f"trial{1}{i+1}",
                    "trainFile" : f"dataset\\{Dataset}_cal_{1}_{i+1}.dat",
                    "testFile" : f"dataset\\{Dataset}_val_{1}_{i+1}.dat"} \
                    #for i in range(1,1,1)]
                    for i in range(1)]
        
        for result in detection_async_parallel(requests):
            
            print(result)
# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 01:04:14 2022

@author: kawano
"""

import subprocess
from concurrent.futures import ThreadPoolExecutor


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


if __name__ == "__main__":
    Dataset = "Nomalization_aburahaya"
    

    requests = [{"trial" : f"{1}_{i}",
                "dataset" : Dataset, 
                "jarFile" : "target\MoFGBML-23.0.0-SNAPSHOT-Basic2.jar", 
                "algroithmID" : f"Basic\{Dataset}",
                "parallelCores" : "6",
                "experimentID" : f"trial{1}{i}",
                "trainFile" : f"dataset\\{Dataset}_cal_{1}_{i}.dat",
                "testFile" : f"dataset\\{Dataset}_val_{1}_{i}.dat"} \
                for i in range(1,6,1) ]
    
    for result in detection_async_parallel(requests):
        
        print(result)
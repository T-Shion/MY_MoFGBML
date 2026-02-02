# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 01:04:14 2022

@author: kawano

使用方法:
1. 使用したいプロパティファイルを指定する
   - properties_file_to_use 変数にプロパティファイル名を設定
   - 例: properties_file_to_use = 'consts2.properties'
   
2. スクリプトを実行すると、指定されたプロパティファイルがconsts.propertiesにコピーされる
   
3. その後、MoFGBML_Basicが実行される際に、コピーされたプロパティファイルが使用される
"""

import subprocess
import configparser
import shutil
import os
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

def read_properties(file_path):
    properties = {}
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            stripped_line = line.strip()
            if stripped_line.startswith('#') or not stripped_line.strip():
                continue  # Skip comments and blank lines
            
            key, value = line.strip().split('=')
            properties[key] = value
    return properties

def modify_property(file_path, key, new_value):
    properties = read_properties(file_path)
    print(properties[key])
    properties[key] = new_value
    print(properties[key])
    with open(file_path, 'w', encoding='utf-8') as file:
        for key, value in properties.items():
            file.write(f'{key}={value}\n')

def copy_properties_file(source_properties_file):
    """
    指定されたプロパティファイルをconsts.propertiesにコピーする
    """
    target_file = 'consts.properties'
    
    if os.path.exists(source_properties_file):
        shutil.copy2(source_properties_file, target_file)
        print(f"プロパティファイルをコピーしました: {source_properties_file} -> {target_file}")
    else:
        print(f"エラー: プロパティファイルが見つかりません: {source_properties_file}")
        return False
    
    return True

# 直接読み込んで編集する方法
properties_file = 'C:/Users/TakasakiShion/Documents/MoFGBML/MoFGBML_Basic/consts.properties'

#modify_property(properties_file, 'RAND_SEED', '2')

""""""
#属性削除したやつの1段階MoFGBMLの実行中
"""
fish_name = ['dojo(irrigation-2)','kawamutsu(irrigation-2)','motsugo(irrigation-2)','oikawa(irrigation-2)','tamoroko(irrigation-2)',
             'dojo(irrigation-3)','kawamutsu(irrigation-3)','motsugo(irrigation-3)','oikawa(irrigation-3)','tamoroko(irrigation-3)',
             'dojo(sin-cos)','kawamutsu(sin-cos)','motsugo(sin-cos)','oikawa(sin-cos)','tamoroko(sin-cos)',
             'dojo(normal)','kawamutsu(normal)','motsugo(normal)','oikawa(normal)','tamoroko(normal)',
             'dojo(Nomalization)','kawamutsu(Nomalization)','motsugo(Nomalization)','oikawa(Nomalization)','tamoroko(Nomalization)',
             ]

fish_name = ['dojo(2month-1)','kawamutsu(2month-1)','motsugo(2month-1)','oikawa(2month-1)','tamoroko(2month-1)',
             'dojo(2month-2)','kawamutsu(2month-2)','motsugo(2month-2)','oikawa(2month-2)','tamoroko(2month-2)',
             'dojo(気象)','kawamutsu(気象)','motsugo(気象)','oikawa(気象)','tamoroko(気象)',
             'dojo(旧暦)','kawamutsu(旧暦)','motsugo(旧暦)','oikawa(旧暦)','tamoroko(旧暦)',
             'dojo(sin-cos-clock)','kawamutsu(sin-cos-clock)','motsugo(sin-cos-clock)','oikawa(sin-cos-clock)','tamoroko(sin-cos-clock)',
             'kawamutsu(mutual_upper)','kawamutsu(mutual_lower)','kawamutsu(RF_upper)','kawamutsu(RF_lower)','kawamutsu(lower)','kawamutsu(upper)',
             ]
"""

            
fish_name = ['dojo_mean_2irri', 'dojo_CS5_2irri','dojo_mean_4irri','dojo_CS5_4irri',
            'kawamutsu_mean_2irri', 'kawamutsu_CS5_2irri','kawamutsu_mean_4irri','kawamutsu_CS5_4irri',
            'motsugo_mean_2irri', 'motsugo_CS5_2irri','motsugo_mean_4irri','motsugo_CS5_4irri',
            'oikawa_mean_2irri', 'oikawa_CS5_2irri','oikawa_mean_4irri','oikawa_CS5_4irri',
            'tamoroko_mean_2irri', 'tamoroko_CS5_2irri','tamoroko_mean_4irri','tamoroko_CS5_4irri']

fish_name = ['dojo', 'kawamutsu','motsugo','oikawa','tamoroko',
            ]
properties_file_to_use_index = ['consts1.properties','consts2.properties','consts3.properties', 'consts4.properties', 'consts5.properties']
# 5回実行　全てのデータを使う場合・CVではない場合・シードのみ変更
"""
for i in range(5):

    properties_file_to_use = properties_file_to_use_index[i]
    # プロパティファイルをコピー
    if not copy_properties_file(properties_file_to_use):
        print("プロパティファイルのコピーに失敗しました。デフォルトのconsts.propertiesを使用します。")
    
    # 実行
    for j in range(len(fish_name)):

        if __name__ == "__main__":
            
            Dataset = fish_name[j]

            requests = [{"trial" : f"{1}_{i+1}",
                        "dataset" : Dataset, 
                        "jarFile" : "target\\MoFGBML-23.0.0-SNAPSHOT-Basic3.jar", 
                        "algroithmID" : f"Basic\\{Dataset}",
                        "parallelCores" : "3",
                        "experimentID" : f"trial{1}{i+1}",
                        "trainFile" : f"dataset\\{Dataset}_cal_{1}_{i+1}.dat",
                        "testFile" : f"dataset\\{Dataset}_val_{1}_{i+1}.dat"} \
                        #for i in range(1,1,1)]
                        ]
            
            for result in detection_async_parallel(requests):
                
                print(result)

"""
# CVの場合・シードは変更しない
properties_file_to_use = properties_file_to_use_index[0]
# プロパティファイルをコピー
if not copy_properties_file(properties_file_to_use):
    print("プロパティファイルのコピーに失敗しました。デフォルトのconsts.propertiesを使用します。")

# 実行
for j in range(len(fish_name)):

    if __name__ == "__main__":
        
        Dataset = fish_name[j]

        requests = [{"trial" : f"{1}_{i+1}",
                    "dataset" : Dataset, 
                    "jarFile" : "target\\MoFGBML-23.0.0-SNAPSHOT-Basic3.jar", 
                    "algroithmID" : f"Basic\\{Dataset}",
                    "parallelCores" : "3",
                    "experimentID" : f"trial{1}{i+1}",
                    "trainFile" : f"dataset\\{Dataset}_cal_{1}_{i+1}.dat",
                    "testFile" : f"dataset\\{Dataset}_val_{1}_{i+1}.dat"} \
                    for i in range(0,3,1)]
                    
        
        for result in detection_async_parallel(requests):
            
            print(result)


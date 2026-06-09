# testing changes for GitHub branch

import requests

from bs4 import BeautifulSoup
import pandas as pd
import time
import re
import numpy as np
from selenium import webdriver
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.expected_conditions import visibility_of_element_located
# URL of the website to scrape
CPGs = open("CPGs.txt", "r")
data = CPGs.read() 
# replacing end splitting the text  
# when newline ('\n') is seen. 
data_into_list = data.split("\n") 
CPGs.close() 
for i in range(len(data_into_list)):
    dr = webdriver.Chrome(r"C:\Users\kevma\Documents\Jupyter_Notebook\Jupyter\Web_Scraping\chromedriver-win64\chromedriver-win64\chromedriver.exe")
    CPG = data_into_list[i]
    dr.get("https://databrowser.researchallofus.org/snvsindels/%s"%(CPG)) #https://realpython.github.io/fake-jobs/") #"https://databrowser.researchallofus.org/variants/BRCA2")
    soup = BeautifulSoup(dr.page_source,"html.parser")
    test2 = WebDriverWait(dr, 60).until(EC.visibility_of_all_elements_located((By.XPATH, "//*[@id='childView']/div[4]/div")))
    i=0
    for clicking in test2:
        clicking.click()
        ClinVar = dr.find_element(By.XPATH, "//*[@id='childView']/div[5]/div/div[1]/div[7]")
        ClinVar.click()
        try:
            dr.find_element(By.XPATH, "//*[@id='likely pathogenic']").click()
            i = i+1
        except:
            pass
        try:
            dr.find_element(By.XPATH, "//*[@id='pathogenic']").click()
            i = i+1
        except:
            pass
        try:
            dr.find_element(By.XPATH, "//*[@id='risk factor']").click()
            i = i+1
        except:
            pass
    dr.find_element(By.XPATH, "//*[@id='childView']/div[5]/div/div[2]/button[2]").click()
    variable = str(input('Did you apply the Clinical Variant Filtering?: (Y or N") '))
    if variable == "Y":
        list = []
        list = dr.find_elements(By.XPATH, "//div[contains(@class,'row-layout') and contains(string(),'likely pathogenic') or contains(string(),'pathogenic') or contains(string(),'risk factor')]")
    else:
        continue
    df = pd.DataFrame()
    list_new2 = []    
    for data in list:
        list_new2.append(str(data.text))
    list_split = []
    for data in list_new2:
        list_split.append(data.split("\n"))
    list_split_final = pd.DataFrame()
    list_split_final = list_split[0]
    if i == 1:
        popped_item =list_split_final[22:-1]
    elif i == 2:
        popped_item = list_split_final[23:-1]
    elif i == 3:
        popped_item = list_split_final[24:-1]
    else:
        print("List Split Error")
    sub0 = popped_item[0::9]
    sub1 = popped_item[1::9]
    sub2 = popped_item[2::9]
    sub3 = popped_item[3::9]
    sub4 = popped_item[4::9]
    sub5 = popped_item[5::9]
    sub6 = popped_item[6::9]
    sub7 = popped_item[7::9]
    sub8 = popped_item[8::9]
    list_list = [sub0, sub1,sub2,sub3,sub4,sub5,sub6, sub7, sub8]
    test = pd.DataFrame(list_list)
    frequency = test.T
    test2 = dr.find_elements(By.XPATH, "//*[@id='childView']/div[6]/div/div[1]/div/div[1]")
    for clicking in test2:
        clicking.click()
        dr.implicitly_wait(1)
    variable = str(input('Did all of the windows open?: (Y or N") '))
    if variable == "Y":
        list_ancestry = []
        list_ancestry = dr.find_elements(By.XPATH, "//div[contains(@style,'border-top: 1px solid rgb(221, 224, 228); border-right: 1px solid rgb(221, 224, 228); border-bottom: none; border-left: none; border-image: initial; padding: 0.5rem; display: flex; flex-direction: row; align-items: center;')]")
    else:
        print("Re-run the script and be patient")
    df2 = pd.DataFrame()
    list_ancestry2 = []
    k = 0
    for data in list_ancestry:
        print(k)
        list_ancestry2.append(str(data.text))
        k = k+1
    sub0 = list_ancestry2[0::40]
    sub1 = list_ancestry2[1::40]
    sub2 = list_ancestry2[2::40]
    sub3 = list_ancestry2[3::40]
    sub4 = list_ancestry2[4::40]
    sub5 = list_ancestry2[5::40]
    sub6 = list_ancestry2[6::40]
    sub7 = list_ancestry2[7::40]
    sub8 = list_ancestry2[8::40]
    sub9 = list_ancestry2[9::40]
    sub10 = list_ancestry2[10::40]
    sub11 = list_ancestry2[11::40]
    sub12 = list_ancestry2[12::40]
    sub13 = list_ancestry2[13::40]
    sub14 = list_ancestry2[14::40]
    sub15 = list_ancestry2[15::40]
    sub16 = list_ancestry2[16::40]
    sub17 = list_ancestry2[17::40]
    sub18 = list_ancestry2[18::40]
    sub19 = list_ancestry2[19::40]
    sub20 = list_ancestry2[20::40]
    sub21 = list_ancestry2[21::40]
    sub22 = list_ancestry2[22::40]
    sub23 = list_ancestry2[23::40]
    sub24 = list_ancestry2[24::40]
    sub25 = list_ancestry2[25::40]
    sub26 = list_ancestry2[26::40]
    sub27 = list_ancestry2[27::40]
    sub28 = list_ancestry2[28::40]
    sub29 = list_ancestry2[29::40]
    sub30 = list_ancestry2[30::40]
    sub31 = list_ancestry2[31::40]
    sub32 = list_ancestry2[32::40]
    sub33 = list_ancestry2[33::40]
    sub34 = list_ancestry2[34::40]
    sub35 = list_ancestry2[35::40]
    sub36 = list_ancestry2[36::40]
    sub37 = list_ancestry2[37::40]
    sub38 = list_ancestry2[38::40]
    sub39 = list_ancestry2[39::40]
    sub40 = list_ancestry2[40::40]
    ancestry_list = [sub0, sub1,sub2,sub3,sub4,sub5,sub6, sub7, sub8,sub9,sub10,sub11,sub12,sub13,sub14,sub15,sub16,sub17,sub18,sub19,sub20,sub21,sub22,sub23,sub24,sub25,sub26,sub27,sub28,sub29,sub30,sub31,sub32,sub33,sub34,sub35,sub36,sub37,sub38,sub39,sub40]
    ancestry_table = pd.DataFrame(ancestry_list)
    ancestry_final = ancestry_table.T
    result = pd.concat([frequency, ancestry_final], axis=1)
    dr.close()
    ##result.drop(['Unnamed: 0'], axis =1, inplace = True)
   # result.drop(['40'], axis=1,inplace=True)
   # result.drop(['35','36','37','38','39'], axis =1, inplace=True)
   # result.columns=['Variant ID','Gene', 'Consequence','Variant Type','ClinVar Significance','Total Allele Count','Total Allele Number','Total Allele Frequency', 'Total Homozygote Count','African','African Allele Count','African Allele Number','African Allele Frequency','African Homozygote Count','East Asian','East Asian Allele Count','East Asian Allele Number','East Asian Allele Frequency','East Asian Homozygote Count','European','European Allele Count','European Allele Number','European Allele Frequency','European Homozygote Count','Latin American','Latin American Allele Count','Latin American Allele Number','Latin American Allele Frequency','Latin American Homozygote Count','Middle Eastern','Middle Eastern Allele Count','Middle Eastern Allele Number','Middle Eastern Allele Frequency','Middle Eastern Homozygote Count','South Asian','South Asian Allele Count','South Asian Allele Number','South Asian Allele Frequency','South Asian Homozygote Count','Remaining','Remaining Allele Count','Remaining Allele Number','Remaining Allele Frequency', 'Remaining Homozygote Count']
    print(result)
    result.to_csv('C:/Users/kevma/Documents/Jupyter_Notebook/Jupyter/Web_Scraping/Fixed/CPGs_for_NASA_IWS_abstract/%s.csv'%(CPG))

import requests
from numpy import array
from bs4 import BeautifulSoup
import pandas as pd
import time
import re
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
options = webdriver.ChromeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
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
    dr = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    #dr = webdriver.Chrome(r"C:\Users\kevma\Documents\Jupyter_Notebook\Jupyter\Web_Scraping\chromedriver-win64\chromedriver-win64\chromedriver.exe")
    CPG = data_into_list[i]
    dr.get("https://databrowser.researchallofus.org/snvsindels/%s"%(CPG)) #https://realpython.github.io/fake-jobs/") #"https://databrowser.researchallofus.org/variants/BRCA2")
    soup = BeautifulSoup(dr.page_source,"html.parser")
    test2 = WebDriverWait(dr, 60).until(EC.visibility_of_all_elements_located((By.XPATH, "//*[@id='childView']/div[4]/div")))
    filters_count=0
    for clicking in test2:
        clicking.click()
        ClinVar = dr.find_element(By.XPATH, "//*[@id='childView']/div[5]/div/div[1]/div[7]")
        ClinVar.click()
        try:
            dr.find_element(By.XPATH, "//*[@id='likely pathogenic']").click()
            filters_count = filters_count+1
        except:
            pass
        try:
            dr.find_element(By.XPATH, "//*[@id='pathogenic']").click()
            filters_count = filters_count+1
        except:
            pass
        try:
            dr.find_element(By.XPATH, "//*[@id='risk factor']").click()
            filters_count = filters_count+1
        except:
            pass
    dr.find_element(By.XPATH, "//*[@id='childView']/div[5]/div/div[2]/button[2]").click()
    scroll_bar = dr.find_element(By.XPATH, "//*[@id='childView']/div[6]")
    scroll_bar.click()
    for i in range(0,200):
        scroll_bar.send_keys(Keys.PAGE_DOWN)
    for i in range(0,200):
        scroll_bar.send_keys(Keys.PAGE_UP)
    variable = str(input('Did you apply the Clinical Variant Filtering?: (Y or N) '))
    if variable == "Y":
        list = []
        list = dr.find_elements(By.XPATH, "//div[contains(@class,'row-layout') and contains(string(),'likely pathogenic') or contains(string(),'pathogenic') or contains(string(),'risk factor')]")
    else:
        continue
    list_new2 = []    
    for data in list:
        list_new2.append(str(data.text))
    list_split = []
    for data in list_new2:
        list_split.append(data.split("\n"))
    list_split_final = pd.DataFrame()
    list_split_final = list_split[0]
    if filters_count == 1:
        popped_item =list_split_final[22:-1]
    elif filters_count == 2:
        popped_item = list_split_final[23:-1]
    elif filters_count == 3:
        popped_item = list_split_final[24:-1]
    else:
        print("List Split Error")
    sub0, sub1, sub2, sub3, sub4, sub5, sub6, sub7, sub8 = popped_item[0::9],popped_item[1::9],popped_item[2::9],popped_item[3::9],popped_item[4::9],popped_item[5::9],popped_item[6::9],popped_item[7::9],popped_item[8::9]
    list_list = [sub0, sub1,sub2,sub3,sub4,sub5,sub6, sub7, sub8]
    test = pd.DataFrame(list_list)
    frequency = test.T
    test2 = dr.find_elements(By.XPATH, "//*[@id='childView']/div[6]/div/div[1]/div")
    for clickable in test2: 
        clickable.click()
    dr.implicitly_wait(10)
    variable = str(input('Did all of the windows open?: (Y or N) '))
    if variable == "Y":
        list_ancestry = []
        list_ancestry2 = []
        for j in range(2, len(test2)+2):
            #print(j)
            ancestry = dr.find_element(By.XPATH, "//*[@id='childView']/div[6]/div[%s]/div/div[3]/div[1]/div[2]" % j).text
            sub = [z for y in ancestry.split("\n") for z in y.split("\n")]
            list_ancestry2.append(sub)    
    else: 
        print("Re-run the script and be patient")
    ancestry_table = pd.DataFrame(data = list_ancestry2)#, columns = ['sub0', 'sub1','sub2','sub3','sub4','sub5','sub6', 'sub7','sub8','sub9','sub10','sub11','sub12','sub13','sub14','sub15','sub16','sub17','sub18','sub19','sub20','sub21','sub22','sub23','sub24','sub25','sub26','sub27','sub28','sub29','sub30','sub31','sub32','sub33','sub34','sub35','sub36','sub37','sub38','sub39','sub40'])
    result = pd.concat([frequency, ancestry_table], axis=1)
    print(result)
    result_rows = result.shape[0]
    rs_num = []
    i = 2
    for ii in range(result_rows):
        print(ii)
        xpath = "//*[@id='childView']/div[6]/div[%s]/div/div[2]/div[5]/span[2]/a" % i
        try:
            rs = dr.find_element(By.XPATH, xpath)
            rs_num.append(str(rs.text))
            i = i+1
        except:
            rs = '-'
            rs_num.append(rs)
            i= i+1        
    rs_num = pd.DataFrame(rs_num)
    rs_num_T = rs_num.T
    result = result.assign(rs_num=rs_num)
    dr.close()
    result = result.drop(result.columns[[44,45,46,47,48]], axis=1)
    result.columns=['Variant ID','Gene', 'Consequence','Variant Type','ClinVar Significance','Total Allele Count','Total Allele Number','Total Allele Frequency', 'Total Homozygote Count','African','African Allele Count','African Allele Number','African Allele Frequency','African Homozygote Count','East Asian','East Asian Allele Count','East Asian Allele Number','East Asian Allele Frequency','East Asian Homozygote Count','European','European Allele Count','European Allele Number','European Allele Frequency','European Homozygote Count','Latin American','Latin American Allele Count','Latin American Allele Number','Latin American Allele Frequency','Latin American Homozygote Count','Middle Eastern','Middle Eastern Allele Count','Middle Eastern Allele Number','Middle Eastern Allele Frequency','Middle Eastern Homozygote Count','South Asian','South Asian Allele Count','South Asian Allele Number','South Asian Allele Frequency','South Asian Homozygote Count','Remaining','Remaining Allele Count','Remaining Allele Number','Remaining Allele Frequency', 'Remaining Homozygote Count','rs_number']
    print(result)
    result.to_csv('C:/Users/kevma/Documents/Jupyter_Notebook/Jupyter/Web_Scraping/SNP_w_rs/%s.csv'%(CPG))

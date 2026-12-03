import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib

def create_embedding(text_list):
  r=requests.post("http://localhost:11434/api/embed" , json={
    "model":"bge-m3",
    "input": text_list
  })

  embedding=r.json()["embeddings"]
  return embedding



jsons=os.listdir("newjsons")   #list all the jsons
my_dicts=[]                 #create empty list dictionary
chunk_id=0

for json_file in jsons:
    with open(f"newjsons/{json_file}") as f:
         content=json.load(f)
    print(f"creating embeddings for {json_file}") 
    embeddings=create_embedding([c['text'] for c in content['chunks']] )   #guves list fo all the text in a chunk

    for i,chunk in enumerate(content['chunks']):
       chunk['chunk_id']=chunk_id
       chunk['embedding']=embeddings[i]
       chunk_id+=1
       my_dicts.append(chunk)
#print(my_dic
# 
# ts)      
#break applied just to process only one chunk

df=pd.DataFrame.from_records(my_dicts)
#save this dataframe
joblib.dump(df,'embeddings.joblib')


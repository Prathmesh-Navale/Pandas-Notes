import pandas as pd
#Creating dataframe using dictinory
data={'Name':['Kallu','Pratham'],
      'Age':[20,21],
      'Salary':[150000,130000]}
df=pd.DataFrame(data)
print(df,'\n')


#creating dataframe using list
data=[['Kallu',20,150000],['Pratham',21,130000]]
df=pd.DataFrame(data,columns=['Name','Age','Salary'])
print(df)
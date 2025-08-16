import pandas as pd
data={'Name':["Kallu","Pratham"],
      "Age":[20,21]}
df=pd.DataFrame(data)



#  Add new column 
df['Salary']=[150000,130000]
# print(df)

# Add new column with scaler value
df['New_col']=50
# print(df)


#using assign() method to add multiple column s:
df=df.assign(new_col_1=[1,2],new_col_2=5)
# print(df)

# Using pop() method ot remove and return  a column
remove_col=df.pop('new_col_2')
# print(df)

# delete a column using del keyword
del df['new_col_1']
# print(df)

df.rename(columns={'New_col':'Number'},inplace=True)
print(df)









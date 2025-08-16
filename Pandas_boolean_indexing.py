import pandas as pd
#Boolean indexing
data={'A':[1,2,3,4],
      'B':['a','b','c','d']}
df=pd.DataFrame(data)
print(df)

# Create a boolean mask besed on a condition
print("Create a boolean mask bases on a condition")
mask=df['A']>2
print(mask)

# Appling boolean mask 
print("Appling boolean mask")
result=df[mask]
print(result)



# Combining boolean mask with logical operator
print("Combining boolean mask with logcal operator")
mask_combined=(df['A']>2) & (df['B']=='c')
result_combined=df[mask_combined]
print(result_combined)



#  Using the not operator () to negate a boolean mask
print("Using the not operator () to negate a boolean mask")
mask_negate=mask
result_negate=df[mask_negate]
print(result_negate)


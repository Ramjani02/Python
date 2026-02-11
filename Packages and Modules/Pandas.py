#2-->PANDAS
#Common Pandas & Methods
#>>Structure info--.shape,.size,.ndim,.column,.index,.dtype,.values
#>>Preview--.head(),.tail()
#>>Selection--df[col],df.loc[],df.iloc[]
#>>Statistics-- .describe(),.mean(),.max(),.min(),.sum(),.unique(),.ununique()
#>>Cleaning--.isnull(),.dropna(),.fillna()
#>>Operation--.sort_values(),.apply(),.groupby()
#>>File Handling--pd.read_clipboard csv(),.to csv()




import pandas as pd
#i->Create a DataFrame
data={
    "Name":["abc","def","ghi","jkl","mno"],
    "Age": [21,22,23,None,24],
    "City": ["Chennai","Madurai","Trichy","Madurai","Trichy"]
}
df=pd.DataFrame(data)
print("_____________________originai DataFrame__________________")
print(df)

#ii->Structure info
print("\n Shapes:",df.shape)
print("\n Colums:",df.columns)
print("\n Data Types:",df.dtypes)

#iii->Preview
print("\n First 2 rows:",df.head(2))
print("\n Last 2rows:",df.tail(2))

#iv->Selection
print("\n Only Name column:",df["Name"])
print("\n Row with index 1:",df.loc[1])

#v->Statistics
print("\n Summary statistics:",df.describe())
print("\n Average age:",df["Age"].mean())
print("Unique Cities:",df["City"].unique())

#vi->Cleaning
print("\n Check Null Values:", df.isnull())
print("\n Drop Null Values:",df.dropna())
print("\n Fill Null woth somevalues:",df.fillna(16))

#vii->Operations
print("\n Sorted by age:",df.sort_values("Age"))
print("\n Age +1 :",df["Age"].apply(lambda x: x+1 if pd.notnull(x)else x)) 
print("\n Group by city:", df.groupby("City"),["Name"])

#viii->File Handling (save and load)
df.to_csv("people.csv",index=False)
loaded=pd.read_csv("people.csv")
print("\n CSV Loaded Back",loaded)
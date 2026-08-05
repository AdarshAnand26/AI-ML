import pandas as pd
#Dictionary of list in dataframe
# info={
#     "Name" : ["Adarsh", "Suruti", "Rohit", "Sakshi"],
#     "Age" : [20, 21, 22, 23],
#     "Gender" : ["Male", "Female", "Male", "Female"]
# }
# df=pd.DataFrame(info)
# print(df)

#List of list in dataframe
# info= [["Adarsh", 20, "Male"], ["Suruti", 21, "Female"], ["Rohit", 22, "Male"], ["Sakshi", 23, "Female"]]
# df=pd.DataFrame(info,columns=["Name", "Age", "Gender"])
# print(df)

#read csv file in dataframe
# df=pd.read_csv("employee_data.csv")
# print(df)

#read json file in dataframe
# df=pd.read_json("employee_data.json")
# print(df)

#Assignment Problems
df=pd.read_csv("IRIS.csv")
# print(df)
# df1=df[0:10]
# print(df1)
# print(df.shape)
# print(df.dtypes)
print(df.groupby('sepal_length').agg(["mean","std","min","max"]))
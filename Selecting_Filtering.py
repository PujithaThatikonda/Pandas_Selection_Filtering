import pandas as pd
employee={"EmployeeID":[201,202,203,204,205,206,207,208,209,210],
          "Name":['Sarah','Michael','Jennifer','David','Lisa','James','Emma','Robert','Sophia','William'],
          "Department":['Engineering','Sales','Marketing','Engineering','HR','Sales','Engineering','Marketing','Sales','HR'],
          "Salary":[85000,62000,71000,92000,58000,68000,78000,75000,65000,60000],
          "Performance Score":[4,3,5,5,4,4,3,4,5,3],
          "Years of Service":[5,3,7,8,4,6,2,5,4,3]}

df=pd.DataFrame(employee)
print(df)
#Select and display only the 'Name', 'Department', and 'Salary' columns
print(df[['Name','Department','Salary']])
#Use iloc to display the employee at row position 5
print(df.iloc[4:5])
#Use loc to display the employee with EmployeeID 208
print(df.loc[df['EmployeeID']==208])
#all employees from the 'Engineering' department
print(df[df['Department']=="Engineering"])
#all employees with Salary greater than 70000
print(df[df['Salary']>70000])
#display employees from 'Sales' department with Performance Score >= 4
print(df[(df['Department']=="Sales") & (df['Performance Score']>=4)])
#Sort the entire DataFrame by Salary in descending order and display the top 3 highest-paid employees
sort=df.sort_values('Salary',ascending=False)
print([sort])
print(sort.iloc[0:3])
#Sort by Department (ascending) and then by Salary (descending) within each department
print(df.sort_values(['Department','Salary'],ascending=[True,False]))







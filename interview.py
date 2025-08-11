# 📌 Pandas Interview Questions & Answers
# 1. What is Pandas, and why is it used?
# Answer:
# Pandas is a Python open-source library for data manipulation and analysis.
# It provides two main data structures:

# Series: One-dimensional labeled array.

# DataFrame: Two-dimensional labeled data structure.

# Example:

import pandas as pd
df = pd.DataFrame({'Name': ['Alice', 'Bob'], 'Age': [25, 30]})
print(df)

# Pandas is widely used for:
# Cleaning and transforming data
# Handling missing values
# Aggregating and summarizing datasets

# 2. Difference between Series and DataFrame?
# Answer:

# Feature	Series	DataFrame
# Dimension	1D	2D
# Axis	Single axis	Two axes (rows & columns)
# Example	Column or row	Table

# Example:
# Series
s = pd.Series([1, 2, 3])
# DataFrame
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})

# 3. How do you read and write CSV files in Pandas?
# Answer
# Read CSV
df = pd.read_csv('data.csv')
# Write CSV
df.to_csv('output.csv', index=False)

# 4. How to handle missing values?
# Answer:
# Drop missing values
df.dropna(inplace=True)

# Fill missing values
df.fillna(0, inplace=True)
# Forward fill
df.fillna(method='ffill', inplace=True)


# 5. How to filter rows based on conditions?
# Answer:

# Filter where Age > 25
df[df['Age'] > 25]

# Multiple conditions
df[(df['Age'] > 25) & (df['Name'] == 'Alice')]

# 6. Explain loc vs iloc
# Answer:
# Method	Works on	Example loc	Labels	

df.loc[2, 'Name']

# iloc Integer index positions	

df.iloc[2, 1]

# 7. How to group data in Pandas?
# Answer:groupby() is useful for aggregation, summarization, and transformations.

df.groupby('Department')['Salary'].mean()

# 8. Explain merge vs join vs concat
# Answer:

# merge(): Similar to SQL joins (inner, left, right, outer).

# join(): Join on index or column keys.

# concat(): Stack DataFrames vertically or horizontally.

# Example:
# pd.merge(df1, df2, on='ID', how='inner')
# pd.concat([df1, df2], axis=0)

# 9. How to apply a function to a DataFrame column?
# Answer:
# df['Salary'] = df['Salary'].apply(lambda x: x * 1.1)

# 10. How to pivot and unpivot (melt) a DataFrame?
# Answer:

# Pivot
# df.pivot(index='Date', columns='Product', values='Sales')

# Melt (unpivot)
pd.melt(df, id_vars=['Date'], var_name='Product', value_name='Sales')

# 11. What are vectorized operations, and why are they faster?
# Answer:
# Vectorized operations use underlying C code to operate on entire arrays without Python loops.

# Example:
df['Double'] = df['Value'] * 2  # Vectorized (fast)

# 12. How to improve Pandas performance?
# Answer:

# Use categorical data types for repetitive strings.
# Use vectorized operations instead of loops.
# Use read_csv() with dtype to avoid type inference.
# Use chunk processing for large files.

# 13. How do you detect and remove duplicate rows?
# Answer:
df.drop_duplicates(inplace=True)

# 14. How to perform window functions like rolling average?
# Answer:

df['RollingAvg'] = df['Sales'].rolling(window=3).mean()

# 15. How to merge DataFrames with different keys?
# Answer:

# pd.merge(df1, df2, left_on='emp_id', right_on='id', how='outer')

# 16. How to get the top N rows by a column value?
# Answer:

# df.nlargest(5, 'Salary')
# 17. How to check memory usage of a DataFrame?
# Answer:

df.info(memory_usage='deep')

# 18. Explain query() method
# Answer:

df.query('Age > 25 and Department == "IT"')

# It makes filtering more readable.

# 19. How to reshape data using stack() and unstack()?
# Answer:

df.stack()   # Converts columns into row indices
df.unstack() # Converts row index into columns

# 20. Advanced: How to speed up groupby with transform()?
# Answer:

df['Normalized'] = df['Value'] / df.groupby('Category')['Value'].transform('sum')

Basic Level (Q1–Q20)

1. What is Pandas?
A Python library for data analysis and manipulation.


import pandas as pd
2. What is a Series?
1D labeled array.


pd.Series([10, 20, 30], name='Scores')
3. What is a DataFrame?
2D labeled data structure (table).


pd.DataFrame({'Name': ['A', 'B'], 'Age': [25, 30]})
4. Read CSV file


pd.read_csv('file.csv')
5. Write DataFrame to CSV


df.to_csv('file.csv', index=False)
6. Check first 5 rows


df.head()
7. Check last 5 rows


df.tail()
8. View DataFrame info


df.info()
9. Describe numeric columns


df.describe()
10. Select column


df['Age']
11. Select multiple columns


df[['Name', 'Age']]
12. Filter rows


df[df['Age'] > 25]
13. Multiple conditions


df[(df['Age'] > 25) & (df['Dept'] == 'IT')]
14. loc vs iloc


df.loc[2, 'Name']  # label-based
df.iloc[2, 1]      # index-based

15. Drop missing values
df.dropna()

16. Fill missing values
df.fillna(0)

17. Group by
df.groupby('Dept')['Salary'].mean()


18. Merge DataFrames
pd.merge(df1, df2, on='ID', how='inner')


19. Concatenate DataFrames
pd.concat([df1, df2], axis=0)


20. Apply function to column
df['Salary'] = df['Salary'].apply(lambda x: x*1.1)


Intermediate Level (Q21–Q50)
                    
21. Convert to datetime

df['Date'] = pd.to_datetime(df['Date'])


22. Set column as index
df.set_index('ID', inplace=True)


23. Reset index
df.reset_index(drop=True)


24. Sort values
df.sort_values(by=['Dept', 'Salary'], ascending=[True, False])


25. Rename columns
df.rename(columns={'old': 'new'}, inplace=True)


26. Check null values
df.isnull().sum()


27. Replace values
df['Status'].replace({'Pending': 'P'}, inplace=True)


28. Check data types
df.dtypes

29. Change column type
df['Age'] = df['Age'].astype(float)


30. Filter with isin()
df[df['Dept'].isin(['HR', 'IT'])]


31. Drop columns
df.drop(['Col1', 'Col2'], axis=1)


32. Append rows
pd.concat([df, new_df], ignore_index=True)


33. Correlation matrix
df.corr()


34. Fill missing with median per group
df['Value'] = df.groupby('Category')['Value'].transform(lambda x: x.fillna(x.median()))


35. Check if empty
df.empty


36. Transpose
df.T

37. Read specific columns
pd.read_csv('file.csv', usecols=['Name'])


38. Read first N rows
pd.read_csv('file.csv', nrows=100)


39. Read in chunks
for chunk in pd.read_csv('large.csv', chunksize=5000):
    process(chunk)


40. Unique values
df['Dept'].unique()


41. Count unique
df['Dept'].nunique()


42. Shape of DataFrame
df.shape


43. Clip values
df['Score'] = df['Score'].clip(0, 100)


44. Create dummy variables
pd.get_dummies(df, columns=['Dept'])


45. Shift column values
df['PrevSales'] = df['Sales'].shift(1)

46. Cumulative sum per group
df['CumSales'] = df.groupby('Category')['Sales'].cumsum()


47. Max value row per group
df.loc[df.groupby('Category')['Sales'].idxmax()]


48. Random sample
df.sample(n=5, random_state=42)


49. Query method
df.query('Age > 30 and Dept == "IT"')


50. Melt DataFrame
pd.melt(df, id_vars=['Date'], var_name='Product', value_name='Sales')


Advanced Level (Q51–Q100)
                

(These will dive deeper into performance, time series, and tricky transformations.)

51. Vectorized string operations

df['Name'].str.upper()


52. Extract numbers from string
df['Number'] = df['Text'].str.extract('(\d+)')


53. Count words in string column
df['WordCount'] = df['Text'].str.split().str.len()


54. Remove spaces in column names
df.columns = df.columns.str.strip()


55. Check duplicated rows
df.duplicated()


56. Drop duplicates
df.drop_duplicates(inplace=True)


57. nlargest values
df.nlargest(5, 'Salary')


58. nsmallest values
df.nsmallest(5, 'Salary')


59. Rank values
df['Rank'] = df['Score'].rank()


60. Cut continuous data into bins
pd.cut(df['Age'], bins=[0, 18, 35, 60], labels=['Young', 'Adult', 'Senior'])


61. qcut for quantile-based bins
pd.qcut(df['Salary'], q=4)


62. Resample time series
df.resample('M', on='Date')['Sales'].sum()


63. Rolling average
df['MA7'] = df['Sales'].rolling(7).mean()


64. Expanding sum
df['Cumulative'] = df['Sales'].expanding().sum()


65. Covariance matrix
df.cov()


66. Convert to categorical
df['Dept'] = df['Dept'].astype('category')



67. Memory usage
df.info(memory_usage='deep')


68. Optimize numeric columns
df['col'] = pd.to_numeric(df['col'], downcast='integer')


69. Convert DataFrame to dict
df.to_dict('records')


70. JSON to DataFrame
pd.read_json('file.json')


71. Export to Excel
df.to_excel('file.xlsx', index=False)


72. Read from Excel
pd.read_excel('file.xlsx')


73. Filter by regex on column names
df.filter(regex='^Sales')


74. Set multiple index columns
df.set_index(['Year', 'Month'])


75. Stack method
df.stack()


76. Unstack method
df.unstack()


77. Cross-tabulation
pd.crosstab(df['Dept'], df['Gender'])


78. Pivot table
df.pivot_table(index='Dept', values='Salary', aggfunc='mean')


79. explode lists into rows
df.explode('ListColumn')


80. Assign new column
df.assign(NewCol=df['A'] + df['B'])


81. Replace NaN with forward fill
df.fillna(method='ffill')


82. Replace NaN with backward fill
df.fillna(method='bfill')


83. Filter rows with regex
df[df['Name'].str.contains('^A', regex=True)]


84. Drop rows by index list
df.drop(index=[0, 1])


85. Multi-level column names
df.columns = pd.MultiIndex.from_tuples([('A', 'x'), ('A', 'y')])


86. Rename index values
df.rename(index={0: 'first'})


87. Iterate over DataFrame rows
for idx, row in df.iterrows():
    print(row['Name'])


88. itertuples for faster iteration
for row in df.itertuples():
    print(row.Name)


89. Convert index to column
df.reset_index()


90. Drop index name
df.index.name = None


91. Slicing rows by index labels
df.loc['2023-01-01':'2023-02-01']


92. Slicing rows by index positions
df.iloc[0:5]


93. Using eval for expressions
df.eval('Total = Price * Quantity')


94. where method
df['High'] = df['Value'].where(df['Value'] > 50, 0)


95. mask method
df['Low'] = df['Value'].mask(df['Value'] < 50, 0)


96. check all values true per column
df.all()


97. check any value true per column
df.any()


98. Assign index name
df.index.name = 'RowID'


99. Get frequency count of values
df['Dept'].value_counts()


100. Filter out columns with all NaN
df.dropna(axis=1, how='all')



📌 Pandas Interview Questions — Set 2 (Q101–Q200)
                                       
Data Creation & Indexing (Q101–Q110)
                          

101. Create DataFrame with a range of dates
pd.date_range(start='2024-01-01', periods=10, freq='D')


102. Create DataFrame from NumPy array
import numpy as np

pd.DataFrame(np.random.rand(3, 3), columns=list('ABC'))

103. Create DataFrame with custom index names
pd.DataFrame({'A': [1, 2]}, index=['row1', 'row2'])


104. Create MultiIndex from arrays
pd.MultiIndex.from_arrays([['A', 'A', 'B'], [1, 2, 1]])


105. Create MultiIndex from product
pd.MultiIndex.from_product([['A', 'B'], [1, 2]])


106. Create empty DataFrame with column names
pd.DataFrame(columns=['A', 'B'])


107. Create Series with custom index
pd.Series([10, 20], index=['x', 'y'])


108. Check index type
type(df.index)


109. Rename index levels
df.index.set_names(['Level1', 'Level2'], inplace=True)


110. Sort by index
df.sort_index()


Selection & Filtering (Q111–Q120)
                       


111. Select alternate rows
df.iloc[::2]


112. Select alternate columns
df.iloc[:, ::2]


113. Select rows where column starts with a letter
df[df['Name'].str.startswith('A')]


114. Select rows where column ends with a string
df[df['Name'].str.endswith('son')]


115. Select rows where column contains substring
df[df['Text'].str.contains('error')]


116. Select rows using lambda
df[df['Value'].apply(lambda x: x > 10)]


117. Filter rows based on length of string
df[df['Name'].str.len() > 5]


118. Negate a filter condition
df[~(df['Age'] > 30)]


119. Filter rows with multiple string matches
df[df['City'].isin(['NY', 'LA'])]


120. Use query with variables
min_age = 25
df.query('Age > @min_age')


Aggregation & Grouping (Q121–Q130)
                        

121. Group by multiple columns
df.groupby(['Dept', 'Role']).size()


122. Aggregate multiple functions
df.groupby('Dept')['Salary'].agg(['mean', 'max'])



123. Named aggregation
df.groupby('Dept').agg(avg_salary=('Salary', 'mean'))



124. Custom aggregation function
df.groupby('Dept')['Sales'].agg(lambda x: x.sum() / 1000)


125. Filter groups based on condition
df.groupby('Dept').filter(lambda x: x['Sales'].mean() > 5000)


126. Group-wise normalization
df['Norm'] = df.groupby('Dept')['Value'].transform(lambda x: x / x.sum())


127. Group by index
df.groupby(df.index)['Sales'].sum()


128. MultiIndex groupby
df.groupby(['Year', 'Month'])['Sales'].sum()


129. Group and sort
df.groupby('Dept')['Salary'].mean().sort_values(ascending=False)


130. Expand groups into separate DataFrames
groups = dict(tuple(df.groupby('Dept')))


Merging, Joining & Reshaping (Q131–Q140)
131. Merge with suffixes for duplicate column names
pd.merge(df1, df2, on='ID', suffixes=('_left', '_right'))


132. Merge on index
df1.merge(df2, left_index=True, right_index=True)


133. Left join with missing fills
pd.merge(df1, df2, how='left').fillna(0)


134. Merge multiple DataFrames
from functools import reduce
reduce(lambda left, right: pd.merge(left, right, on='ID'), [df1, df2, df3])


135. Concat along columns
pd.concat([df1, df2], axis=1)


136. Concat with keys
pd.concat([df1, df2], keys=['DF1', 'DF2'])


137. Melt with multiple id_vars
pd.melt(df, id_vars=['Date', 'Store'])


138. Wide to long
pd.wide_to_long(df, stubnames='Value', i='ID', j='Year')


139. Pivot with multiple aggfunc
df.pivot_table(index='Dept', values='Salary', aggfunc=['mean', 'max'])


140. Cross join
df1.merge(df2, how='cross')


📌 Pandas Interview Questions — Set 2 Continued (Q141–Q200)
                                                 
Data Cleaning & Transformation (Q141–Q150)
                                
141. Replace multiple columns’ missing values at once
df.fillna({'Age': 0, 'Salary': df['Salary'].mean()})


142. Remove outliers using IQR
Q1 = df['Value'].quantile(0.25)
Q3 = df['Value'].quantile(0.75)
IQR = Q3 - Q1
df = df[~((df['Value'] < (Q1 - 1.5 * IQR)) | (df['Value'] > (Q3 + 1.5 * IQR)))]


143. Apply log transformation to a column
import numpy as np
df['LogValue'] = np.log(df['Value'] + 1)


144. Standardize a column
df['Zscore'] = (df['Value'] - df['Value'].mean()) / df['Value'].std()


145. Normalize a column between 0–1
df['Norm'] = (df['Value'] - df['Value'].min()) / (df['Value'].max() - df['Value'].min())


146. Remove leading/trailing spaces from all string columns
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)



147. Replace all NaNs with Mode
df.fillna(df.mode().iloc[0], inplace=True)


148. Convert column to lowercase
df['Name'] = df['Name'].str.lower()


149. Map values in a column using a dict
df['Grade'] = df['Grade'].map({'A': 4, 'B': 3, 'C': 2})


150. Reverse the order of rows
df[::-1]



Time Series & Date Handling (Q151–Q160)
                             

151. Extract year from datetime
df['Year'] = df['Date'].dt.year


152. Extract month name
df['MonthName'] = df['Date'].dt.month_name()


153. Calculate days between two dates
(df['EndDate'] - df['StartDate']).dt.days


154. Shift dates forward by N days
df['NextWeek'] = df['Date'] + pd.Timedelta(days=7)


155. Filter rows between two dates
df[(df['Date'] >= '2024-01-01') & (df['Date'] <= '2024-02-01')]


156. Resample by week
df.resample('W', on='Date')['Sales'].sum()


157. Find month start dates
df['MonthStart'] = df['Date'].dt.to_period('M').dt.to_timestamp()


158. Find month end dates
df['MonthEnd'] = df['Date'] + pd.offsets.MonthEnd(0)


159. Create datetime from year/month/day columns
df['Date'] = pd.to_datetime(df[['Year', 'Month', 'Day']])


160. Check if date is weekend
df['IsWeekend'] = df['Date'].dt.weekday >= 5


Performance Optimization (Q161–Q170)
                          

161. Read CSV faster by specifying dtypes
pd.read_csv('file.csv', dtype={'ID': 'int32', 'Category': 'category'})


162. Use category dtype to save memory
df['Dept'] = df['Dept'].astype('category')


163. Avoid loops — use vectorized operations
df['Total'] = df['Price'] * df['Qty']


164. Use inplace=True to avoid extra copies
df.dropna(inplace=True)


165. Chunk large file processing
for chunk in pd.read_csv('big.csv', chunksize=50000):
    process(chunk)


166. Convert datetime column to period for grouping
df['Month'] = df['Date'].dt.to_period('M')


167. Use .values or .to_numpy() for NumPy speed
arr = df['Value'].to_numpy()


168. Drop unused categories in categorical columns
df['Category'] = df['Category'].cat.remove_unused_categories()


169. Use .at for faster scalar access
df.at[5, 'Name']


170. Use .iat for faster integer-location access
df.iat[5, 2]


Advanced Indexing & MultiIndex (Q171–Q180)
                                

171. Swap levels in MultiIndex
df.swaplevel(0, 1)


172. Sort by multiple index levels
df.sort_index(level=[0, 1])


173. Index slice with pd.IndexSlice
idx = pd.IndexSlice
df.loc[idx['A', :], :]



174. Reset only one level of MultiIndex
df.reset_index(level='LevelName')



175. Drop index levels
df.droplevel(0, axis=0)


176. Rename MultiIndex levels
df.index.set_names(['NewLevel1', 'NewLevel2'])


177. Select data from MultiIndex using tuple
df.loc[('A', 1)]


178. Convert MultiIndex to columns
df.reset_index()


179. Set multiple columns as index
df.set_index(['Year', 'Month'])


180. Create MultiIndex from DataFrame columns
pd.MultiIndex.from_frame(df[['A', 'B']])


Specialized Functions & Tricks (Q181–Q190)
181. Combine first non-null values from two columns
df['Result'] = df['Col1'].combine_first(df['Col2'])


182. Clip negative values to zero
df['Value'] = df['Value'].clip(lower=0)


183. Count missing values per column
df.isna().sum()


184. Convert boolean to int
df['Flag'] = df['Flag'].astype(int)


185. Get rows where all columns are NaN
df[df.isna().all(axis=1)]

186. Get rows where any column is NaN
df[df.isna().any(axis=1)]


187. Assign column based on condition
df['Category'] = np.where(df['Value'] > 50, 'High', 'Low')


188. Repeat DataFrame rows N times
df.loc[df.index.repeat(3)]


189. Duplicate a column
df['Copy'] = df['Original']


190. Remove punctuation from string column
df['Clean'] = df['Text'].str.replace(r'[^\w\s]', '', regex=True)


Exporting & I/O (Q191–Q200)


191. Write multiple DataFrames to Excel sheets
with pd.ExcelWriter('multi.xlsx') as writer:
    df1.to_excel(writer, sheet_name='Sheet1')
    df2.to_excel(writer, sheet_name='Sheet2')


192. Append DataFrame to existing CSV
df.to_csv('file.csv', mode='a', header=False)



193. Save DataFrame as pickle
df.to_pickle('file.pkl')


194. Read DataFrame from pickle
pd.read_pickle('file.pkl')


195. Save DataFrame to JSON
df.to_json('file.json', orient='records')


196. Read DataFrame from clipboard
pd.read_clipboard()


197. Copy DataFrame
df_copy = df.copy()


198. Save DataFrame to HTML
df.to_html('file.html')


199. Read HTML tables into DataFrames
pd.read_html('file.html')


200. Save DataFrame to SQL database
from sqlalchemy import create_engine
engine = create_engine('sqlite://', echo=False)
df.to_sql('table_name', con=engine)
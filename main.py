# STEP 1A
# Import SQL Library and Pandas
import sqlite3
import pandas as pd

# STEP 1B
# Connect to the database
conn = sqlite3.connect('example.db')


# STEP 2
# Replace None with your code
df_first_five = pd.read_sql_query("SELECT * " \
                                  "FROM table " \
                                  "LIMIT 5", conn)
print(df_first_five)
# STEP 3
# Replace None with your code
df_five_reverse = pd.read_sql_query("SELECT * " \
                                    "FROM table " \
                                    "LIMIT 5 " \
                                    "ORDER BY id DESC", conn)       
print(df_five_reverse)
# STEP 4
# Replace None with your code
df_alias = pd.read_sql_query("SELECT name AS employee_name " \
"FROM table", conn)
print(df_alias)

# STEP 5
# Replace None with your code
df_executive = pd.read_sql_query("SELECT * " \
                                 "FROM table " \
                                 "WHERE is_executive = 1", conn)
print(df_executive)

# STEP 6
# Replace None with your code
df_name_length = pd.read_sql_query("SELECT name, " \
                                   "LENGTH(name) AS name_length " \
                                   "FROM table", conn)
print(df_name_length)
# STEP 7
# Replace None with your code
df_short_title = pd.read_sql_query("SELECT * " \
                                   "FROM table " \
                                   "WHERE LENGTH(title) < 10", conn)
print(df_short_title)

# STEP 8
# Replace None with your code
sum_total_price = pd.read_sql_query("SELECT SUM(price) AS total_price " \
                                    "FROM table", conn)

print(sum_total_price)
# STEP 9
# Replace None with your code
df_day_month_year = pd.read_sql_query("SELECT strftime('%d', date) AS day, strftime('%m', date) AS month, " \
                                      "strftime('%Y', date) AS year " \
                                      "FROM table", conn)
print(df_day_month_year)
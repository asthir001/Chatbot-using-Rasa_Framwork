import sqlite3
from openpyxl import load_workbook

conn = sqlite3.connect('techvanza.db')
wb = load_workbook('techvanza.xlsx')
ws = wb['event1']

conn.execute("create table if not exists events (id Integer primary key, name Text, description Text, schedule Text)")
conn.execute("create table if not exists contact (id Integer primary key, name Text, event Text, email)")
# for i in range(1, 11):
#     temp_str = "insert into events (name ,description, schedule) values ('{0}', '{1}', '{2}')".format(ws.cell(i,2).value, str(ws.cell(i,3).value), str(ws.cell(i,4).value))
#     conn.execute(temp_str)
# conn.commit()

content = conn.execute("select * from events")
for i in content:
    print(i)

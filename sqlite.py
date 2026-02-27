import sqlite3

connection = sqlite3.connect('student.db')

cursor = connection.cursor()

table_info = '''
CREATE TABLE STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25),
MARKS INT)
'''

cursor.execute(table_info)

#insert some values into the table
cursor.execute('''INSERT INTO STUDENT VALUES("Arnab","CSE","A",87)''')
cursor.execute('''INSERT INTO STUDENT VALUES("Rohit","CSE","C",71)''')
cursor.execute('''INSERT INTO STUDENT VALUES("Bikash","IT","A",83)''')
cursor.execute('''INSERT INTO STUDENT VALUES("Ronit","EE","B",66)''')

data = cursor.execute('''SELECT * FROM STUDENT''')

for row in data:
    print(row)

connection.commit()
connection.close()
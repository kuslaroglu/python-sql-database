import sqlite3
import os


def create_database() :
    if os.path.exists('students.db') :
        os.remove('students.db')

    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    return conn, cursor

def create_table(cursor) :
    cursor.execute('''
    CREATE TABLE Students ( id INTEGER PRIMARY KEY,
                            name VARCHAR NOT NULL, 
                            age INTEGER,
                            email VARCHAR UNIQUE,
                            city VARCHAR)
        
''')


    cursor.execute('''
    CREATE TABLE Courses (
        id INTEGER PRIMARY KEY,
        course_name VARCHAR NOT NULL,
        instructor TEXT,
        credits INTEGER
    )
    ''')

def insert_sample_data(cursor):
    students = [
        (1,'Alice Johnson',20,'alice@gmail.com','New York'),
        (2,'Bob Smith', 19,'bob@gmail.com','Chicago'),
        (3,'Carol White', 21,'carol@gmail.com','Boston'),
        (4,'David Brown', 20,'david@gmail.com','New York'),
        (5,'Emma Davis', 22,'emma@gmail.com','Seattle')
    ]
    cursor.executemany("INSERT INTO Students VALUES (?,?,?,?,?)", students)


    courses = [
        (1,'Python Programming','Dr. Anderson',3),
        (2, 'Web Development', 'Prof. Wilson', 4),
        (3, 'Data Science', 'Dr. Taylor', 3),
        (4, 'Mobile Apps', 'Prof. Garcia', 2),
    ]
    cursor.executemany("INSERT INTO Courses VALUES (?,?,?,?)", courses)

    print("Inserted sample data")


def basic_sql_operations(cursor) :
    #1)SELECT ALL
    print("-----------select all-------------")
    cursor.execute("SELECT * FROM Students")
    records = cursor.fetchall()
    for row in records :
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Email: {row[3]}, City: {row[4]}")

    #2)Select columns
    print("-----------select colums------------")
    cursor.execute("SELECT name,age FROM Students")
    records = cursor.fetchall()
    print(records)

    #3) Where clause
    print("-----------Where age = 20------------")
    cursor.execute("SELECT * FROM Students WHERE age = 20")
    records = cursor.fetchall()
    for row in records :
        print(row)

    #4) where with string
    print("-----------Where city = New York------------")
    cursor.execute("SELECT * FROM Students WHERE city = 'New York'")
    records = cursor.fetchall()
    for row in records:
        print(row)

    #5) ORDER BY
    print("-----------order by age------------")
    cursor.execute("SELECT * FROM Students ORDER BY age")
    records = cursor.fetchall()
    for row in records:
        print(row)

        # 5) LIMIT
        print("-----------LIMIT 3------------")
        cursor.execute("SELECT * FROM Students LIMIT 3")
        records = cursor.fetchall()
        for row in records:
            print(row)

def sql_update_delete_insert_operations(conn,cursor) :
    #1 INSERT
    cursor.execute("INSERT INTO Students VALUES (6,'Frank Miller',23,'frank@gmail.com','Miami')",)
    conn.commit()

    #2 UPDATE
    cursor.execute("UPDATE Students SET age = 24 WHERE id = 6")
    conn.commit()

    #3 delete
    cursor.execute("DELETE FROM Students WHERE id = 6")
    conn.commit()


def aggregate_functions(cursor):
    #1Count
    print("-----------aggregate functions count------------")
    cursor.execute("SELECT COUNT (*) FROM Students")
    #result = cursor.fetchall() liste icinde tupleler dondurur
    #print(result[0][0]) listenin ilk elemaninin ilk degerini buluruz
    result = cursor.fetchone() #lise degil tek eleman dondurur
    print(result[0])

    # 2 Average
    print("-----------aggregate functions average------------")
    cursor.execute("SELECT AVG (age) FROM Students")
    result = cursor.fetchone()  # lise degil tek eleman dondurur
    print(result[0])

    # 3 max min
    print("-----------aggregate functions max min------------")
    cursor.execute("SELECT MAX(age), MIN(age) FROM Students")
    result = cursor.fetchone()  # lise degil tek eleman dondurur
    print(result)

    # 3 group by
    print("-----------aggregate functions group by------------")
    cursor.execute("SELECT city, COUNT(*) FROM Students GROUP BY city")
    result = cursor.fetchall()
    print(result)

def answers(cursor) :
    print("1. butun kurslari bilgilerini getirin")
    cursor.execute("SELECT * FROM Courses")
    records = cursor.fetchall()
    print(records)

    print("2. sadece egitmen ve ders ismi getirin")
    cursor.execute("SELECT instructor, course_name FROM Courses")
    record = cursor.fetchall()
    print(record)

    print("3. sadece 21 yas ogrencileri getirin")
    cursor.execute("SELECT * FROM Students WHERE  age = 21")
    record = cursor.fetchall()
    print(record)

    print("4. sadece chicacoda yasanlari getirin")
    cursor.execute("SELECT * FROM Students WHERE  city = 'Chicago'")
    record = cursor.fetchall()
    print(record)

    print("5. sadece dr anderson dersleri")
    cursor.execute("SELECT * FROM Courses WHERE  instructor = 'Dr. Anderson'")
    record = cursor.fetchall()
    print(record)

    print("6. sadece ismi a ile baslayanlar")
    cursor.execute("SELECT * FROM Students WHERE name LIKE 'A%'")
    record = cursor.fetchall()
    print(record)

    print("7. sadece 3 kredi ve uzeri derlseri getirin")
    cursor.execute("SELECT * FROM Courses WHERE credits >= 3")
    record = cursor.fetchall()
    print(record)

    print("8. ogrenciler alfabetik")
    cursor.execute("SELECT * FROM Students order by name asc ")
    record = cursor.fetchall()
    print(record)

    print("9.20 yasindan buyukleri alfabetik olarak")
    cursor.execute("SELECT * FROM Students WHERE age >= 20 ORDER BY name asc ")
    record = cursor.fetchall()
    print(record)

    print("10, sadece new york ve ya chicacoda yasanlari getirin")
    cursor.execute("SELECT * FROM Students WHERE city IN( 'New York','Chicago')")
    record = cursor.fetchall()
    print(record)

    print("11. sadece newyorkta yasamayan getirin")
    cursor.execute("SELECT * FROM Students WHERE city != 'New York'")
    record = cursor.fetchall()
    print(record)

def main() :
    conn, cursor = create_database()

    try :
        create_table(cursor)
        insert_sample_data(cursor)
        basic_sql_operations(cursor)
        sql_update_delete_insert_operations(conn, cursor)
        aggregate_functions(cursor)
        answers(cursor)
        conn.commit() # yapilan degisiklikleri veri tabanina yazmak icin kullanilir.
    except  sqlite3.Error as e :
        print(e)
    finally :
        conn.close()


if __name__ == '__main__' :
    main()

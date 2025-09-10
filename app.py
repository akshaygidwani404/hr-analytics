from flask import Flask, jsonify, render_template
import pyodbc
import os
 
app = Flask(__name__)
 
@app.route('/')
def index():
   print('Request for index page received')
   return render_template('index.html')

@app.route('/employees', methods=['GET'])
def get_employees():
    try:
        conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER=mysqlserver001hrproject.database.windows.net,1433;'
                      'DATABASE=mydb001hrproject; UID=user123; PWD=alok@12345;')
        cursor = conn.cursor()
        cursor.execute("select * from [dbo].[employees];")
        columns = [column[0] for column in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/sap_employees', methods=['GET'])
def get_sap_employees():
    try:
        conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER=mysqlserver001hrproject.database.windows.net,1433;'
                      'DATABASE=mydb001hrproject; UID=user123; PWD=alok@12345;')
        cursor = conn.cursor()
        cursor.execute("select * from [dbo].[sap_employees];")
        columns = [column[0] for column in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/workday_employees', methods=['GET'])
def get_workday_employees():
    try:
        conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER=mysqlserver001hrproject.database.windows.net,1433;'
                      'DATABASE=mydb001hrproject; UID=user123; PWD=alok@12345;')
        cursor = conn.cursor()
        cursor.execute("select * from [dbo].[workday_employees];")
        columns = [column[0] for column in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/ex_employees', methods=['GET'])
def get_ex_employees():
    try:
        conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER=mysqlserver001hrproject.database.windows.net,1433;'
                      'DATABASE=mydb001hrproject; UID=user123; PWD=alok@12345;')
        cursor = conn.cursor()
        cursor.execute("select * from [dbo].[exit_records];")
        columns = [column[0] for column in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": str(e)})
 
if __name__ == '__main__':
    app.run(debug=True)
 

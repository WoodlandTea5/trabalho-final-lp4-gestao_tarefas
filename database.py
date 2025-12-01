import pymysql
import pymysql.cursors  

def get_connection():
    config = {
        'host': 'localhost',
        'user': 'root',       
        'password': '',       
        'database': 'gestao_tarefas',
        'port': 3307,
        'cursorclass': pymysql.cursors.DictCursor
    }
    
    try:
        connection = pymysql.connect(**config)
        return connection
    except Exception as err:
        print(f"Erro ao conectar no banco: {err}")
        return None

if __name__ == "__main__":
    conn = get_connection()
    if conn:
        print("Conexão realizada com sucesso! A ponte está firme.")
        conn.close()
    else:
        print("A ponte caiu. Verifique o XAMPP.")
from flask import Blueprint, jsonify, request
from database import get_connection

tarefas_bp = Blueprint('tarefas', __name__)

@tarefas_bp.route('/tarefas', methods=['GET'])
def listar_tarefas():
    conn = get_connection()
    if not conn:
        return jsonify({"erro": "Erro de conexão"}), 500

    cursor = conn.cursor()
    
    sql = """
        SELECT t.*, 
               u.nome AS nome_usuario, 
               c.nome AS nome_categoria, 
               c.descricao AS descricao_categoria
        FROM tarefas t
        LEFT JOIN usuarios u ON t.id_usuario = u.id
        LEFT JOIN categorias c ON t.id_categoria = c.id
    """
    
    cursor.execute(sql)
    tarefas = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return jsonify(tarefas)

@tarefas_bp.route('/tarefas', methods=['POST'])
def criar_tarefa():
    data = request.get_json()
    
    titulo = data.get('titulo')
    descricao = data.get('descricao')
    id_usuario = data.get('id_usuario')     
    id_categoria = data.get('id_categoria') 

    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "INSERT INTO tarefas (titulo, descricao, id_usuario, id_categoria) VALUES (%s, %s, %s, %s)"
        
        cursor.execute(sql, (titulo, descricao, id_usuario, id_categoria))
        conn.commit()
        
        return jsonify({"mensagem": "Tarefa criada com sucesso!"}), 201
    except Exception as e:
        return jsonify({"erro": f"Erro ao criar tarefa: {str(e)}"}), 500
    finally:
        cursor.close()
        conn.close()

@tarefas_bp.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar_tarefa(id):
    data = request.get_json()
    
    titulo = data.get('titulo')
    descricao = data.get('descricao')
    status = data.get('status') 
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "UPDATE tarefas SET titulo = %s, descricao = %s, status = %s WHERE id = %s"
        cursor.execute(sql, (titulo, descricao, status, id))
        conn.commit()
        return jsonify({"mensagem": "Tarefa atualizada!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@tarefas_bp.route('/tarefas/<int:id>', methods=['DELETE'])
def deletar_tarefa(id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM tarefas WHERE id = %s", (id,))
        conn.commit()
        return jsonify({"mensagem": "Tarefa deletada!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()
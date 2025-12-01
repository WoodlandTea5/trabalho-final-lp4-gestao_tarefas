from flask import Blueprint, jsonify, request
from database import get_connection

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.route('/usuarios', methods=['GET'])
def listar_usuarios():
    conn = get_connection()
    
    if not conn:
        return jsonify({"erro": "Não foi possível conectar ao banco"}), 500
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(usuarios)

@usuarios_bp.route('/usuarios', methods=['POST'])
def criar_usuario():
    novo_usuario = request.get_json()
    
    nome = novo_usuario.get('nome')
    email = novo_usuario.get('email')

    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "INSERT INTO usuarios (nome, email) VALUES (%s, %s)"
        valores = (nome, email)
        cursor.execute(sql, valores)
        
        conn.commit()
        
        return jsonify({"mensagem": "Usuário criado com sucesso!"}), 201
        
    except Exception as e:
        return jsonify({"erro": f"Erro ao criar: {str(e)}"}), 500
    finally:
        cursor.close()
        conn.close()
        
@usuarios_bp.route('/usuarios/<int:id>', methods=['PUT'])
def atualizar_usuario(id):
    dados = request.get_json()
    nome = dados.get('nome')
    email = dados.get('email')
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "UPDATE usuarios SET nome = %s, email = %s WHERE id = %s"
        cursor.execute(sql, (nome, email, id))
        conn.commit()
        
        return jsonify({"mensagem": "Usuário atualizado!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@usuarios_bp.route('/usuarios/<int:id>', methods=['DELETE'])
def deletar_usuario(id):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "DELETE FROM usuarios WHERE id = %s"
        cursor.execute(sql, (id,))
        conn.commit()
        
        return jsonify({"mensagem": "Usuário deletado!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()
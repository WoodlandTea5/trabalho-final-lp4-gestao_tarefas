from flask import Blueprint, jsonify, request
from database import get_connection

categorias_bp = Blueprint('categorias', __name__)

@categorias_bp.route('/categorias', methods=['GET'])
def listar_categorias():
    conn = get_connection()
    
    if not conn:
        return jsonify({"erro": "Não foi possível conectar ao banco"}), 500

    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM categorias")

    categorias = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(categorias)

@categorias_bp.route('/categorias', methods=['POST'])
def criar_categoria():
    novo_categoria = request.get_json()
    
    nome = novo_categoria.get('nome')
    descricao = novo_categoria.get('descricao')

    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "INSERT INTO categorias (nome, descricao) VALUES (%s, %s)"
        valores = (nome, descricao)
        cursor.execute(sql, valores)
        
        conn.commit()
        
        return jsonify({"mensagem": "Categoria criada com sucesso!"}), 201
        
    except Exception as e:
        return jsonify({"erro": f"Erro ao criar: {str(e)}"}), 500
    finally:
        cursor.close()
        conn.close()
        
@categorias_bp.route('/categorias/<int:id>', methods=['PUT'])
def atualizar_categoria(id):
    dados = request.get_json()
    nome = dados.get('nome')
    descricao = dados.get('descricao')
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try: 
        sql = "UPDATE categorias SET nome = %s, descricao = %s WHERE id = %s"
        cursor.execute(sql, (nome, descricao, id))
        conn.commit()
        
        return jsonify({"mensagem": "Categoria atualizada!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()


@categorias_bp.route('/categorias/<int:id>', methods=['DELETE'])
def deletar_categoria(id):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        sql = "DELETE FROM categorias WHERE id = %s"
        cursor.execute(sql, (id,))
        conn.commit()
        
        return jsonify({"mensagem": "Categoria deletada!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conn.close()
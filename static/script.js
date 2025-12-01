const API_URL = 'http://127.0.0.1:5000/tarefas';

function mostrarAba(aba) {
    document.getElementById('aba-tarefa').style.display = 'none';
    document.getElementById('aba-usuario').style.display = 'none';
    document.getElementById('aba-categoria').style.display = 'none';
    document.getElementById(`aba-${aba}`).style.display = 'block';
}

async function salvarUsuario(event) {
    event.preventDefault();
    const nome = document.getElementById('nome-user').value;
    const email = document.getElementById('email-user').value;

    try {
        const res = await fetch('/usuarios', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ nome, email })
        });

        if (res.ok) {
            alert("Usuário cadastrado!");
            document.getElementById('nome-user').value = ''; 
            document.getElementById('email-user').value = '';
            carregarOpcoes();
            mostrarAba('tarefa'); 
        } else {
            alert("Erro ao criar usuário (Verifique se o email já existe)");
        }
    } catch (erro) {
        console.error(erro);
    }
}

async function salvarCategoria(event) {
    event.preventDefault();
    const nome = document.getElementById('nome-cat').value;
    const descricao = document.getElementById('desc-cat').value;

    try {
        const res = await fetch('/categorias', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ nome, descricao })
        });

        if (res.ok) {
            alert("Categoria criada!");
            document.getElementById('nome-cat').value = '';
            document.getElementById('desc-cat').value = '';
            carregarOpcoes(); 
            mostrarAba('tarefa'); 
        }
    } catch (erro) {
        console.error(erro);
    }
}

async function carregarOpcoes() {
    try {
        const [resUsers, resCats] = await Promise.all([
            fetch('/usuarios'),
            fetch('/categorias')
        ]);

        const usuarios = await resUsers.json();
        const categorias = await resCats.json();

        const selectUser = document.getElementById('id_usuario');
        selectUser.innerHTML = '<option value="">Selecione um usuário...</option>';
        usuarios.forEach(u => {
            selectUser.innerHTML += `<option value="${u.id}">${u.nome}</option>`;
        });

        const selectCat = document.getElementById('id_categoria');
        selectCat.innerHTML = '<option value="">Selecione uma categoria...</option>';
        categorias.forEach(c => {
            selectCat.innerHTML += `<option value="${c.id}">${c.nome}</option>`;
        });

    } catch (erro) {
        console.error("Erro ao carregar opções:", erro);
    }
}

async function carregarTarefas() {
    const resposta = await fetch(API_URL);
    const tarefas = await resposta.json();
    const tabela = document.getElementById('lista-tarefas');
    tabela.innerHTML = '';

    tarefas.forEach(tarefa => {
        tabela.innerHTML += `
            <tr>
                <td>${tarefa.id}</td>
                <td>${tarefa.titulo}</td>
                <td>${tarefa.descricao}</td>
                
                <td>${tarefa.nome_usuario}</td>
                <td>${tarefa.nome_categoria}</td>
                <td>${tarefa.descricao_categoria}</td>
                
                <td>${tarefa.status}</td>
                <td>
                    <button class="btn-editar" 
                        onclick="prepararEdicao('${tarefa.id}', 
                        '${tarefa.titulo}', 
                        '${tarefa.descricao}', 
                        '${tarefa.id_usuario}', 
                        '${tarefa.id_categoria}', 
                        '${tarefa.status}')">
                        Editar
                    </button>
                    <button class="btn-excluir" onclick="deletarTarefa(${tarefa.id})">
                        Excluir
                    </button>
                </td>
            </tr>
        `;
    });
}

async function salvarTarefa(event) {
    event.preventDefault();

    const id = document.getElementById('id-tarefa').value;
    const titulo = document.getElementById('titulo').value;
    const descricao = document.getElementById('descricao').value;
    const id_usuario = document.getElementById('id_usuario').value;
    const id_categoria = document.getElementById('id_categoria').value;
    const status = document.getElementById('status').value;

    const dados = { titulo, descricao, id_usuario, id_categoria, status };

    let metodo = 'POST';
    let url = API_URL;

    if (id) {
        metodo = 'PUT';
        url = `${API_URL}/${id}`;
    }

    await fetch(url, {
        method: metodo,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dados)
    });

    limparFormulario();
    carregarTarefas();
}

async function deletarTarefa(id) {
    if (confirm("Tem certeza?")) {
        await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
        carregarTarefas();
    }
}

function prepararEdicao(id, titulo, descricao, idUser, idCat, status) {
    document.getElementById('id-tarefa').value = id;
    document.getElementById('titulo').value = titulo;
    document.getElementById('descricao').value = descricao;
    document.getElementById('id_usuario').value = idUser;
    document.getElementById('id_categoria').value = idCat;
    document.getElementById('status').value = status;
    document.querySelector('.btn-salvar').innerText = 'Atualizar';
}

function limparFormulario() {
    document.getElementById('form-tarefa').reset();
    document.getElementById('id-tarefa').value = '';
    document.getElementById('status').value = 'pendente';
    document.querySelector('.btn-salvar').innerText = 'Salvar Tarefa';
}

window.onload = function() {
    carregarOpcoes();
    carregarTarefas();
}
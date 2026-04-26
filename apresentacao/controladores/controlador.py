from flask import Blueprint, render_template, request, redirect, url_for, flash

def criar_blueprint_biblioteca(catalogo_service, cesta_service, review_service):
    # Passamos os serviços por injeção ao criar o Blueprint
    biblioteca_bp = Blueprint('biblioteca', __name__, template_folder='../templates')

    @biblioteca_bp.route("/", methods=["GET"])
    def index():
        usuario_logado = "Artur"
        livros_disponiveis = catalogo_service.listar_todos_disponiveis()
        itens_cesta = cesta_service.obter_cesta_usuario(usuario_logado)
        
        return render_template(
            "index.html", 
            catalogo=livros_disponiveis, 
            cesta=itens_cesta, 
            usuario=usuario_logado
        )

    @biblioteca_bp.route("/cesta/adicionar", methods=["POST"])
    def adicionar_a_cesta():
        usuario_logado = "Artur"
        livro_id_str = request.form.get("livro_id")

        # Proteção de fronteira: Garante que o que veio não é vazio e é numérico
        if not livro_id_str or not livro_id_str.isdigit():
            flash("ID de livro inválido", "error")
            return redirect(url_for('biblioteca.index'))

        livro_id = int(livro_id_str) # <--- A Conversão

        sucesso, mensagem = cesta_service.adicionar_item(usuario_logado, livro_id)
        flash(mensagem, "success" if sucesso else "error")
        return redirect(url_for('biblioteca.index'))

    @biblioteca_bp.route("/cesta/remover", methods=["POST"])
    def remover_da_cesta():
        usuario_logado = "Artur"
        livro_id_str = request.form.get("livro_id")

        if livro_id_str and livro_id_str.isdigit():
            livro_id = int(livro_id_str)
            cesta_service.remover_item(usuario_logado, livro_id)

        return redirect(url_for('biblioteca.index'))

    @biblioteca_bp.route("/review/adicionar", methods=["POST"])
    def adicionar_review():
        usuario_logado = "Artur"
        livro_id = request.form.get("livro_id")
        texto_review = request.form.get("texto_review")
        
        # A regra de 500 caracteres e palavras ofensivas é processada lá no Domínio
        sucesso, mensagem = review_service.adicionar_review(int(livro_id), usuario_logado, texto_review)
        
        flash(mensagem, "success" if sucesso else "error")
        return redirect(url_for('biblioteca.index'))

    return biblioteca_bp
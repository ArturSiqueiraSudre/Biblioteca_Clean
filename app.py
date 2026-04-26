from flask import Flask

# 1. Importamos APENAS os Adaptadores de TXT (Zero SQLite)
from infraestrutura.sistema_arquivos.catalogo_txt_repositorio import CatalogoTxtRepository
from infraestrutura.sistema_arquivos.cesta_txt_repositorio import CestaTxtRepository
from infraestrutura.sistema_arquivos.review_txt_repositorio import TxtReviewRepository

from aplicacao.servico_catalogo import CatalogoService
from aplicacao.servico_cesta import CestaService
from aplicacao.servico_review import ReviewService
from apresentacao.controladores.controlador import criar_blueprint_biblioteca

def create_app():
    app = Flask(__name__)
    app.secret_key = 'chave_secreta_mvp'

    # 2. Instanciamos a Infraestrutura Concreta (Tudo em TXT)
    catalogo_repo = CatalogoTxtRepository()
    cesta_repo = CestaTxtRepository(catalogo_repo=catalogo_repo)
    review_repo = TxtReviewRepository()

    # 3. Injetamos a infraestrutura nos Serviços (As regras de negócio continuam as mesmas!)
    catalogo_service = CatalogoService(repository=catalogo_repo)
    cesta_service = CestaService(cesta_repo=cesta_repo, catalogo_repo=catalogo_repo)
    review_service = ReviewService(repository=review_repo)

    # 4. Injetamos no Controller e rodamos
    biblioteca_bp = criar_blueprint_biblioteca(
        catalogo_service=catalogo_service,
        cesta_service=cesta_service,
        review_service=review_service
    )

    app.register_blueprint(biblioteca_bp)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
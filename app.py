"""PC Teacher: servidor Flask + Firebase (Authentication e Firestore).

Coleções do Firestore (todas indexadas pelo uid do participante):
  usuarios/{uid}    dados de perfil
  progresso/{uid}   <modulo>_concluido (bool) e <modulo>_concluido_em (data)
  exercicios/{uid}  respostas: { <slug>: { q1: {escolha, correta, tentativas, atualizado_em} } }
  projetos/{uid}    campos do projeto pedagógico

Um módulo só pode ser concluído quando (a) todas as questões dele foram
respondidas corretamente e (b) a etapa do projeto correspondente está
preenchida. Ambas as condições são lidas do Firestore no servidor.
"""
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime
from functools import wraps

import firebase_admin
from firebase_admin import auth, credentials, firestore
from flask import (
    Flask, flash, g, jsonify, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash

from exercicios import EXERCICIOS

# =========================================================
# 1. CONFIGURAÇÃO
# =========================================================
app = Flask(__name__)

_debug = os.environ.get("FLASK_DEBUG") == "1"
_secret = os.environ.get("SECRET_KEY")
if not _secret:
    if not _debug:
        raise RuntimeError(
            "Defina a variável de ambiente SECRET_KEY (uma sequência longa e aleatória). "
            "Ex.: python -c \"import secrets; print(secrets.token_hex(32))\""
        )
    _secret = "chave-apenas-para-desenvolvimento"

app.config.update(
    SECRET_KEY=_secret,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    # Cookie só por HTTPS em produção (Render define RENDER); em localhost usa HTTP normal.
    SESSION_COOKIE_SECURE=bool(os.environ.get("RENDER")) or os.environ.get("SESSION_COOKIE_SECURE") == "1",
)

# Chave pública (Web API Key) do projeto Firebase: usada para verificar senha e
# enviar o e-mail de redefinição pela API REST do Firebase Authentication.
FIREBASE_API_KEY = os.environ.get("FIREBASE_API_KEY", "AIzaSyA1MJh4aS65YtdFyjXZeMbLDRhP4MzbV7I")
FIREBASE_PROJECT_ID = os.environ.get("FIREBASE_PROJECT_ID", "pc-teacher-6c75f")
# Carga horária exibida no certificado (deixe vazio para não exibir).
# Playlist "PCTeacher" (Grupo DJM): o vídeo N da lista é a aula do módulo N.
CARGA_HORARIA = os.environ.get("CARGA_HORARIA", "").strip()

# ---- Firebase Admin SDK ------------------------------------------------
db = None


def _carregar_credenciais():
    bruto = os.environ.get("FIREBASE_CONFIG_JSON")
    if bruto:
        return credentials.Certificate(json.loads(bruto))
    if os.path.exists("serviceAccountKey.json"):
        return credentials.Certificate("serviceAccountKey.json")
    return None


def iniciar_firebase():
    global db
    if firebase_admin._apps:
        db = firestore.client()
        return
    try:
        cred = _carregar_credenciais()
    except Exception as exc:  # JSON inválido, arquivo corrompido etc.
        print(f"ERRO ao carregar credenciais do Firebase: {exc}")
        return
    if cred is None:
        print("AVISO: credenciais do Firebase não encontradas "
              "(FIREBASE_CONFIG_JSON ou serviceAccountKey.json).")
        return
    firebase_admin.initialize_app(cred, {"projectId": FIREBASE_PROJECT_ID})
    db = firestore.client()
    print("INFO: Firebase Admin SDK inicializado.")


iniciar_firebase()

# =========================================================
# 2. CONFIGURAÇÃO DOS MÓDULOS
# =========================================================
# 'projeto': campos do projeto que precisam estar preenchidos para concluir.
# 'video': id do vídeo no YouTube (None mostra "Videoaula em breve").
MODULO_CONFIG = [
    {
        "title": "Introdução ao Pensamento Computacional", "field": "introducao_concluido",
        "slug": "introducao", "template": "conteudo-introducao.html", "order": 1,
        "description": "Entenda o que é o Pensamento Computacional, seus pilares e por que ele é crucial para o futuro.",
        "lessons": 1, "dependency_field": None, "video": "hlstE5oFOhM",
        "projeto": ["nome_projeto", "objetivo", "publico_alvo"],
    },
    {
        "title": "Decomposição", "field": "decomposicao_concluido",
        "slug": "decomposicao", "template": "conteudo-decomposicao.html", "order": 2,
        "description": "Aprenda a quebrar problemas complexos em partes menores e gerenciáveis.",
        "lessons": 1, "dependency_field": "introducao_concluido", "video": "9JVZSMg_Tg8",
        "projeto": ["decomposicao"],
    },
    {
        "title": "Reconhecimento de Padrões", "field": "reconhecimento_padroes_concluido",
        "slug": "rec-padrao", "template": "conteudo-rec-padrao.html", "order": 3,
        "description": "Identifique similaridades e tendências para simplificar a resolução de problemas.",
        "lessons": 1, "dependency_field": "decomposicao_concluido", "video": "rmu0ALQRJSo",
        "projeto": ["rec_padrao"],
    },
    {
        "title": "Abstração", "field": "abstracao_concluido",
        "slug": "abstracao", "template": "conteudo-abstracao.html", "order": 4,
        "description": "Foque apenas nas informações importantes, ignorando detalhes irrelevantes.",
        "lessons": 1, "dependency_field": "reconhecimento_padroes_concluido", "video": "_9v-xLln1ew",
        "projeto": ["abstracao"],
    },
    {
        "title": "Algoritmos", "field": "algoritmo_concluido",
        "slug": "algoritmo", "template": "conteudo-algoritmo.html", "order": 5,
        "description": "Desenvolva sequências lógicas e organizadas para resolver problemas de forma eficaz.",
        "lessons": 1, "dependency_field": "abstracao_concluido", "video": "XS0dBjQku_s",
        "projeto": ["algoritmo"],
    },
    {
        "title": "Projeto Final", "field": "projeto_final_concluido",
        "slug": "projeto-final", "template": "conteudo-projeto-final.html", "order": 6,
        "description": "Aplique todos os pilares do PC para solucionar um desafio prático de sala de aula.",
        "lessons": 1, "dependency_field": "algoritmo_concluido", "video": "a3ORE2UVZ1M",
        "projeto": ["nome_projeto", "objetivo", "publico_alvo", "decomposicao",
                    "rec_padrao", "abstracao", "algoritmo"],
    },
]
MODULO_BY_SLUG = {m["slug"]: m for m in MODULO_CONFIG}
MODULO_BY_FIELD = {m["field"]: m for m in MODULO_CONFIG}
for _m in MODULO_CONFIG:
    _m["exercises"] = len(EXERCICIOS.get(_m["slug"], []))

PROJETO_CAMPOS = ["nome_projeto", "objetivo", "publico_alvo", "decomposicao",
                  "rec_padrao", "abstracao", "algoritmo"]
# Campo do projeto -> módulo que precisa estar liberado para editá-lo.
PROJETO_CAMPO_MODULO = {
    "nome_projeto": "introducao", "objetivo": "introducao", "publico_alvo": "introducao",
    "decomposicao": "decomposicao", "rec_padrao": "rec-padrao",
    "abstracao": "abstracao", "algoritmo": "algoritmo",
}
CAMPOS_PROGRESSO = [m["field"] for m in MODULO_CONFIG]

QUESTOES = {(slug, q["id"]): q for slug, qs in EXERCICIOS.items() for q in qs}


# =========================================================
# 3. ACESSO AO FIRESTORE
# =========================================================
def _doc(colecao, uid):
    snap = db.collection(colecao).document(str(uid)).get()
    return snap.to_dict() if snap.exists else None


def get_projeto_usuario(uid):
    dados = _doc("projetos", uid) or {}
    # compatibilidade com chaves antigas
    if "otimizacao_padrao" in dados:
        dados["rec_padrao"] = dados.pop("otimizacao_padrao")
    if "publico-alvo" in dados:
        dados["publico_alvo"] = dados.pop("publico-alvo")
    projeto = {campo: "" for campo in PROJETO_CAMPOS}
    projeto.update({k: v for k, v in dados.items() if k in PROJETO_CAMPOS and isinstance(v, str)})
    projeto["id"] = uid
    return projeto


def get_respostas(uid):
    """{slug: {qid: {escolha, correta, tentativas}}}"""
    return (_doc("exercicios", uid) or {}).get("respostas", {})


def usuario_logado():
    """Usuário da sessão (com progresso e projeto), calculado uma vez por requisição."""
    if "usuario" in g:
        return g.usuario
    g.usuario = None
    uid = session.get("usuario_id")
    if uid and db is not None:
        dados = _doc("usuarios", uid)
        if dados:
            dados["id"] = uid
            dados["progresso"] = _doc("progresso", uid) or {}
            dados["projeto"] = get_projeto_usuario(uid)
            dados["respostas"] = get_respostas(uid)
            g.usuario = dados
        else:
            session.clear()
    return g.usuario


@app.before_request
def verificar_banco():
    if db is None and request.endpoint not in ("static", None):
        return render_template(
            "erro.html", codigo=503, titulo="Banco de dados indisponível",
            texto="O servidor não conseguiu se conectar ao Firebase. Verifique as credenciais "
                  "(FIREBASE_CONFIG_JSON ou serviceAccountKey.json)."), 503


def requires_auth(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not usuario_logado():
            if request.path.startswith("/api/"):
                return jsonify({"erro": "Sessão expirada. Entre novamente."}), 401
            flash("Você precisa estar logado para acessar esta página.", "warning")
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return wrapper


# =========================================================
# 4. REGRAS DE PROGRESSÃO (exercícios + projeto -> desbloqueio)
# =========================================================
def status_modulo(cfg, usuario):
    """Estado de um módulo calculado a partir do Firestore."""
    slug = cfg["slug"]
    respostas = usuario["respostas"].get(slug, {})
    total = cfg["exercises"]
    corretas = sum(1 for q in EXERCICIOS.get(slug, []) if respostas.get(q["id"], {}).get("correta"))
    projeto = usuario["projeto"]
    faltando = [c for c in cfg["projeto"] if not (projeto.get(c) or "").strip()]
    passos_total = total + len(cfg["projeto"])
    passos_feitos = corretas + (len(cfg["projeto"]) - len(faltando))
    return {
        "exercicios_total": total,
        "exercicios_corretas": corretas,
        "projeto_total": len(cfg["projeto"]),
        "projeto_faltando": faltando,
        "projeto_ok": not faltando,
        "pode_concluir": corretas == total and not faltando,
        "percent": int(passos_feitos * 100 / passos_total) if passos_total else 0,
    }


def modulo_desbloqueado(cfg, progresso):
    dep = cfg.get("dependency_field")
    return True if dep is None else bool(progresso.get(dep, False))


def calculate_progress(usuario):
    progresso_db = usuario.get("progresso", {})
    total_modules = len(MODULO_CONFIG)
    completed = completed_exercises = 0
    modulos = []
    for cfg in MODULO_CONFIG:
        st = status_modulo(cfg, usuario)
        concluido = bool(progresso_db.get(cfg["field"], False))
        liberado = modulo_desbloqueado(cfg, progresso_db)
        if concluido:
            completed += 1
        completed_exercises += st["exercicios_corretas"]
        modulos.append({
            "title": cfg["title"], "description": cfg["description"], "slug": cfg["slug"],
            "order": cfg["order"], "is_unlocked": liberado, "is_completed": concluido,
            "lessons": cfg["lessons"], "exercises": cfg["exercises"],
            "exercises_done": st["exercicios_corretas"], "project_ok": st["projeto_ok"],
            "percent": 100 if concluido else (st["percent"] if liberado else 0),
        })
    total_exercises = sum(m["exercises"] for m in MODULO_CONFIG)
    return {
        "overall_percent": int(completed * 100 / total_modules) if total_modules else 0,
        "completed_modules": completed, "total_modules": total_modules,
        "completed_lessons": completed, "total_lessons": sum(m["lessons"] for m in MODULO_CONFIG),
        "completed_exercises": completed_exercises, "total_exercises": total_exercises,
        "modules": modulos,
    }


# =========================================================
# 5. FIREBASE AUTHENTICATION (API REST)
# =========================================================
class ServicoIndisponivel(Exception):
    pass


def _identitytoolkit(endpoint, payload):
    url = f"https://identitytoolkit.googleapis.com/v1/{endpoint}?key={FIREBASE_API_KEY}"
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        try:
            corpo = json.load(exc)
        except Exception:
            corpo = {}
        if exc.code >= 500:
            raise ServicoIndisponivel() from exc
        return {"erro": corpo.get("error", {}).get("message", "ERRO")}
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ServicoIndisponivel() from exc


def verificar_senha(email, senha):
    """Retorna o uid se e-mail/senha estiverem corretos; senão None."""
    try:
        resp = _identitytoolkit("accounts:signInWithPassword",
                                {"email": email, "password": senha, "returnSecureToken": False})
    except ServicoIndisponivel:
        # Contingência para contas antigas que ainda têm o hash local.
        docs = list(db.collection("usuarios").where("email", "==", email).limit(1).stream())
        if docs:
            d = docs[0].to_dict()
            if d.get("senha_hash") and check_password_hash(d["senha_hash"], senha):
                return docs[0].id
        raise
    return resp.get("localId")


def enviar_email_redefinicao(email):
    try:
        _identitytoolkit("accounts:sendOobCode", {"requestType": "PASSWORD_RESET", "email": email})
        return True
    except ServicoIndisponivel:
        return False


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# =========================================================
# 6. AUTENTICAÇÃO
# =========================================================
@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if usuario_logado():
        return redirect(url_for("modulos"))
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        erro = None
        if len(nome) < 3:
            erro = "Informe seu nome completo."
        elif not EMAIL_RE.match(email):
            erro = "Informe um e-mail válido."
        elif len(senha) < 6:
            erro = "A senha deve ter pelo menos 6 caracteres."
        if erro:
            flash(erro, "danger")
            return render_template("cadastro.html", nome_for_form=nome, email_for_form=email)
        try:
            user_auth = auth.create_user(email=email, password=senha, display_name=nome)
        except auth.EmailAlreadyExistsError:
            flash("Este e-mail já está cadastrado. Tente fazer o login.", "danger")
            return render_template("cadastro.html", nome_for_form=nome, email_for_form=email)
        except Exception as exc:
            flash(f"Não foi possível criar a conta: {exc}", "danger")
            return render_template("cadastro.html", nome_for_form=nome, email_for_form=email)
        uid = user_auth.uid
        try:
            lote = db.batch()
            lote.set(db.collection("usuarios").document(uid), {
                "nome": nome, "email": email, "instituicao": "", "telefone": "",
                "cargo": "Professor(a)", "created_at": firestore.SERVER_TIMESTAMP})
            lote.set(db.collection("projetos").document(uid), {c: "" for c in PROJETO_CAMPOS})
            lote.set(db.collection("progresso").document(uid), {c: False for c in CAMPOS_PROGRESSO})
            lote.set(db.collection("exercicios").document(uid), {"respostas": {}})
            lote.commit()
        except Exception as exc:
            auth.delete_user(uid)  # não deixa conta órfã sem dados
            flash(f"Erro ao salvar seus dados: {exc}", "danger")
            return render_template("cadastro.html", nome_for_form=nome, email_for_form=email)
        flash("Cadastro realizado com sucesso! Faça login para começar.", "success")
        return redirect(url_for("login"))
    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if usuario_logado():
        return redirect(url_for("modulos"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        try:
            uid = verificar_senha(email, senha) if email and senha else None
        except ServicoIndisponivel:
            flash("Serviço de autenticação indisponível no momento. Tente novamente.", "danger")
            return render_template("login.html", email_for_form=email)
        if uid:
            dados = _doc("usuarios", uid)
            if dados:
                session.clear()
                session["usuario_id"] = uid
                flash(f"Bem-vindo(a), {dados.get('nome', '')}!", "success")
                return redirect(url_for("modulos"))
        flash("E-mail ou senha incorretos.", "danger")
        return render_template("login.html", email_for_form=email)
    return render_template("login.html")


@app.route("/esqueci-senha", methods=["GET", "POST"])
def esqueci_senha():
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        if EMAIL_RE.match(email):
            if not enviar_email_redefinicao(email):
                flash("Serviço indisponível no momento. Tente novamente em instantes.", "danger")
                return render_template("esqueci_senha.html", email_for_form=email)
        # Mesma resposta exista ou não a conta (evita descobrir e-mails cadastrados).
        flash("Se o e-mail estiver cadastrado, você receberá um link para redefinir a senha.", "success")
        return redirect(url_for("login"))
    return render_template("esqueci_senha.html", email_for_form=email)


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu da sua conta.", "info")
    return redirect(url_for("index"))


# =========================================================
# 7. PÁGINAS PÚBLICAS
# =========================================================
@app.route("/infor-curso-decomposicao")
def infor_curso_decomposicao():
    return render_template("infor-curso-decomposicao.html", user=usuario_logado())


@app.route("/infor-curso-rec-padrao")
def infor_curso_rec_padrao():
    return render_template("infor-curso-rec-padrao.html", user=usuario_logado())


@app.route("/infor-curso-abstracao")
def infor_curso_abstracao():
    return render_template("infor-curso-abstracao.html", user=usuario_logado())


@app.route("/infor-curso-algoritmo")
def infor_curso_algoritmo():
    return render_template("infor-curso-algoritmo.html", user=usuario_logado())


@app.route("/")
def index():
    return render_template("index.html", user=usuario_logado())


# =========================================================
# 8. ÁREA DO PARTICIPANTE
# =========================================================
@app.route("/dashboard")
@requires_auth
def dashboard():
    return redirect(url_for("modulos"))


@app.route("/perfil", methods=["GET", "POST"])
@requires_auth
def perfil():
    usuario = usuario_logado()
    if request.method == "POST":
        uid = usuario["id"]
        nome = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        telefone = request.form.get("phone", "").strip()
        instituicao = request.form.get("institution", "").strip()
        nova = request.form.get("new_password", "")
        confirma = request.form.get("confirm_password", "")

        erros = []
        if len(nome) < 3:
            erros.append("Informe seu nome completo.")
        if not EMAIL_RE.match(email):
            erros.append("Informe um e-mail válido.")
        if nova and nova != confirma:
            erros.append("As novas senhas digitadas não coincidem.")
        elif nova and len(nova) < 6:
            erros.append("A nova senha deve ter no mínimo 6 caracteres.")
        if erros:
            for e in erros:
                flash(e, "danger")
            return redirect(url_for("perfil"))

        mudancas_auth = {"display_name": nome}
        if email != usuario["email"]:
            mudancas_auth["email"] = email
        if nova:
            mudancas_auth["password"] = nova
        try:
            auth.update_user(uid, **mudancas_auth)
        except auth.EmailAlreadyExistsError:
            flash("Este e-mail já está em uso por outro usuário.", "danger")
            return redirect(url_for("perfil"))
        except Exception as exc:
            flash(f"Não foi possível atualizar a conta: {exc}", "danger")
            return redirect(url_for("perfil"))
        db.collection("usuarios").document(uid).set(
            {"nome": nome, "email": email, "telefone": telefone, "instituicao": instituicao},
            merge=True)
        flash("Dados do perfil atualizados com sucesso!" if not nova
              else "Dados e senha atualizados com sucesso!", "success")
        return redirect(url_for("perfil"))
    return render_template("perfil.html", user=usuario)


@app.route("/progresso")
@requires_auth
def progresso():
    usuario = usuario_logado()
    return render_template("progresso.html", user=usuario, title="Meu Progresso",
                           progresso_data=calculate_progress(usuario))


@app.route("/modulos")
@requires_auth
def modulos():
    usuario = usuario_logado()
    dados = calculate_progress(usuario)
    return render_template("modulos.html", user=usuario, modulos=dados["modules"],
                           progresso_data=dados)


@app.route("/conteudo/<string:modulo_slug>")
@requires_auth
def conteudo_dinamico(modulo_slug):
    usuario = usuario_logado()
    cfg = MODULO_BY_SLUG.get(modulo_slug)
    if not cfg:
        flash("Módulo de conteúdo não encontrado.", "danger")
        return redirect(url_for("modulos"))
    if not modulo_desbloqueado(cfg, usuario["progresso"]):
        flash("Você deve completar o módulo anterior primeiro.", "warning")
        return redirect(url_for("modulos"))

    respostas = usuario["respostas"].get(modulo_slug, {})
    questoes = []
    for q in EXERCICIOS.get(modulo_slug, []):
        r = respostas.get(q["id"])
        estado = None
        if r:
            escolhida = next((o for o in q["opcoes"] if o["letra"] == r.get("escolha")), None)
            if escolhida:
                estado = {"letra": r["escolha"], "correta": bool(r.get("correta")),
                          "racional": escolhida["racional"]}
        questoes.append({
            "id": q["id"], "categoria": q["categoria"], "enunciado": q["enunciado"],
            # o gabarito NÃO vai para o navegador
            "opcoes": [{"letra": o["letra"], "texto": o["texto"]} for o in q["opcoes"]],
            "estado": estado,
        })
    return render_template(
        cfg["template"], user=usuario, progresso=usuario["progresso"], modulo=cfg,
        projeto_data=usuario["projeto"], questoes=questoes,
        estados={q["id"]: q["estado"] for q in questoes if q["estado"]},
        status=status_modulo(cfg, usuario), progresso_data=calculate_progress(usuario),
        concluido=bool(usuario["progresso"].get(cfg["field"])),
    )


@app.route("/concluir-modulo/<string:modulo_nome>", methods=["POST"])
@requires_auth
def concluir_modulo(modulo_nome):
    usuario = usuario_logado()
    cfg = MODULO_BY_SLUG.get(modulo_nome.replace("_", "-"))
    if not cfg:
        flash(f'Módulo "{modulo_nome}" não encontrado.', "danger")
        return redirect(url_for("modulos"))
    if not modulo_desbloqueado(cfg, usuario["progresso"]):
        flash("Você deve completar o módulo anterior primeiro.", "warning")
        return redirect(url_for("modulos"))

    st = status_modulo(cfg, usuario)
    if not st["pode_concluir"]:
        pendencias = []
        if st["exercicios_corretas"] < st["exercicios_total"]:
            pendencias.append(f"acertar todos os exercícios ({st['exercicios_corretas']}/{st['exercicios_total']})")
        if st["projeto_faltando"]:
            pendencias.append("preencher a etapa do projeto")
        flash("Para concluir este módulo, falta " + " e ".join(pendencias) + ".", "warning")
        return redirect(url_for("conteudo_dinamico", modulo_slug=cfg["slug"]))

    if not usuario["progresso"].get(cfg["field"]):
        db.collection("progresso").document(usuario["id"]).set(
            {cfg["field"]: True, cfg["field"] + "_em": firestore.SERVER_TIMESTAMP}, merge=True)
    proximo = next((m for m in MODULO_CONFIG if m["order"] == cfg["order"] + 1), None)
    if proximo:
        flash(f'Módulo "{cfg["title"]}" concluído! Próximo: {proximo["title"]}.', "success")
        return redirect(url_for("modulos"))
    flash("Parabéns! Você concluiu todos os módulos e seu certificado está disponível.", "success")
    return redirect(url_for("certificado"))


# ---- Exercícios (API) ---------------------------------------------------
def _status_json(cfg, usuario):
    st = status_modulo(cfg, usuario)
    st["concluido"] = bool(usuario["progresso"].get(cfg["field"]))
    return st


@app.route("/api/exercicios/<string:slug>/<string:qid>", methods=["POST"])
@requires_auth
def api_responder(slug, qid):
    usuario = usuario_logado()
    cfg = MODULO_BY_SLUG.get(slug)
    q = QUESTOES.get((slug, qid))
    if not cfg or not q:
        return jsonify({"erro": "Questão não encontrada."}), 404
    if not modulo_desbloqueado(cfg, usuario["progresso"]):
        return jsonify({"erro": "Módulo ainda bloqueado."}), 403
    letra = (request.get_json(silent=True) or {}).get("escolha")
    op = next((o for o in q["opcoes"] if o["letra"] == letra), None)
    if op is None:
        return jsonify({"erro": "Alternativa inválida."}), 400

    anterior = usuario["respostas"].get(slug, {}).get(qid)
    if anterior and anterior.get("correta"):
        # já acertada: não regrava (o histórico de tentativas é preservado)
        certa = next(o for o in q["opcoes"] if o["letra"] == anterior["escolha"])
        return jsonify({"correta": True, "racional": certa["racional"], "ja_respondida": True,
                        "status": _status_json(cfg, usuario)})

    registro = {
        "escolha": letra, "correta": bool(op["correta"]),
        "tentativas": (anterior.get("tentativas", 0) if anterior else 0) + 1,
    }
    db.collection("exercicios").document(usuario["id"]).set(
        {"respostas": {slug: {qid: dict(registro, atualizado_em=firestore.SERVER_TIMESTAMP)}}},
        merge=True)
    usuario["respostas"].setdefault(slug, {})[qid] = registro
    return jsonify({"correta": registro["correta"], "racional": op["racional"],
                    "tentativas": registro["tentativas"], "status": _status_json(cfg, usuario)})


@app.route("/api/modulo/<string:slug>/status")
@requires_auth
def api_status(slug):
    cfg = MODULO_BY_SLUG.get(slug)
    if not cfg:
        return jsonify({"erro": "Módulo não encontrado."}), 404
    return jsonify(_status_json(cfg, usuario_logado()))


# ---- Projeto ------------------------------------------------------------
@app.route("/projeto/salvar", methods=["POST"])
@requires_auth
def salvar_projeto():
    """Salva campos do projeto (autosave via fetch). Só aceita campos de módulos liberados."""
    usuario = usuario_logado()
    atualizacao = {}
    for chave, valor in request.form.items():
        if chave not in PROJETO_CAMPOS:
            continue
        cfg = MODULO_BY_SLUG[PROJETO_CAMPO_MODULO[chave]]
        if not modulo_desbloqueado(cfg, usuario["progresso"]):
            continue
        atualizacao[chave] = valor.strip()[:5000]
    if not atualizacao:
        return jsonify({"success": False, "message": "Nenhum dado válido para salvar."}), 400
    db.collection("projetos").document(usuario["id"]).set(atualizacao, merge=True)
    return jsonify({"success": True, "message": "Salvo automaticamente."})


@app.route("/projeto/imprimir")
@requires_auth
def imprimir_projeto():
    """Versão para impressão do projeto (use Imprimir > Salvar como PDF)."""
    usuario = usuario_logado()
    return render_template("projeto-imprimir.html", user=usuario, projeto=usuario["projeto"],
                           hoje=datetime.now().strftime("%d/%m/%Y"))


# ---- Certificado --------------------------------------------------------
def _certificado_disponivel(usuario):
    return all(usuario["progresso"].get(c) for c in CAMPOS_PROGRESSO)


@app.route("/certificado")
@requires_auth
def certificado():
    usuario = usuario_logado()
    return render_template(
        "certificado.html", user=usuario, title="Certificado",
        certificado_disponivel=_certificado_disponivel(usuario),
        progresso_data=calculate_progress(usuario), carga_horaria=CARGA_HORARIA)


@app.route("/certificado/imprimir")
@requires_auth
def imprimir_certificado():
    usuario = usuario_logado()
    if not _certificado_disponivel(usuario):
        flash("Você deve concluir todos os módulos para emitir o certificado.", "warning")
        return redirect(url_for("certificado"))
    data = usuario["progresso"].get("projeto_final_concluido_em") or datetime.now()
    return render_template("certificado-imprimir.html", user=usuario, carga_horaria=CARGA_HORARIA,
                           data_emissao=data.strftime("%d/%m/%Y"))


# =========================================================
# 9. ERROS E EXECUÇÃO
# =========================================================
@app.errorhandler(404)
def nao_encontrado(_e):
    return render_template("erro.html", codigo=404, titulo="Página não encontrada",
                           texto="O endereço não existe ou foi movido."), 404


@app.errorhandler(500)
def erro_interno(_e):
    return render_template("erro.html", codigo=500, titulo="Algo deu errado",
                           texto="Tente novamente em instantes."), 500


if __name__ == "__main__":
    app.run(debug=_debug)

# PC Teacher

Curso de Pensamento Computacional para professores (Flask + Firebase).

## Como funciona o desbloqueio
Um módulo só é concluído quando **todos os exercícios estão corretos** e a **etapa do projeto daquele módulo está preenchida**.
O módulo seguinte libera quando o anterior é concluído. O certificado libera após os 6 módulos.
Tudo é verificado no servidor e salvo no Firestore.

## Firestore (documento por uid)
- `usuarios/{uid}`: nome, e-mail, cargo, ...
- `progresso/{uid}`: `introducao_concluido`, `decomposicao_concluido`, `rec_padrao_concluido`, `abstracao_concluido`, `algoritmo_concluido`, `projeto_final_concluido` (e `*_em`)
- `projetos/{uid}`: `nome_projeto`, `objetivo`, `publico_alvo`, `decomposicao`, `rec_padrao`, `abstracao`, `algoritmo`
- `exercicios/{uid}`: `respostas.{modulo}.{q1..q5}` = `{escolha, correta, tentativas, atualizado_em}`

O gabarito fica só em `exercicios.py` (servidor). Todo acesso ao Firestore é pelo Admin SDK; use regras que neguem acesso direto de clientes (`allow read, write: if false;`).

## Variáveis de ambiente
- `SECRET_KEY` (obrigatória; `python -c "import secrets; print(secrets.token_hex(32))"`)
- `FIREBASE_CONFIG_JSON` (conteúdo da chave de serviço) ou arquivo `serviceAccountKey.json` (não versionar)
- `FIREBASE_API_KEY` (chave web do projeto; usada no login e na recuperação de senha)
- `CARGA_HORARIA` (opcional, ex.: `24 horas`; aparece no certificado)
- `FLASK_DEBUG=1` apenas em desenvolvimento local

## Rodar
    pip install -r requirements.txt
    SECRET_KEY=... FLASK_DEBUG=1 python app.py
Produção (Render): `gunicorn app:app`.

## Conteúdo
Perguntas em `exercicios.py`; configuração dos módulos (vídeos, campos do projeto) em `MODULO_CONFIG` no `app.py`.
Vídeos: playlist PCTeacher (`YOUTUBE_PLAYLIST_ID`); o vídeo N da lista é a aula do módulo N.

# Site 2027 (no ar desde 30/12/2026)
- Treino novo: entrada em `docs/treinos.js` (com `area`, `nome`, `conteudo`; a data sai de "prova dd/mm/aaaa" no `sub`). A lista do início se monta sozinha, por data. Página: copie `docs/camara/index.html` (modelo novo) e troque os textos, o quadro do topo (número de temas) e a tabela.
- Página feita no modelo ANTIGO: acrescente o slug em SLUGS de `gera.py` e rode `python3 fontes/site-2027/gera.py treinos`. As já migradas são puladas.
- Rodada ou aula gratuita nova: só `docs/gratis.js`.
- Resultado de recurso ou depoimento novo: só `docs/depoimentos.js` (alimenta /resultados, o início e /recurso). Regras no topo do arquivo.
- Textos do início, /recurso, /enviar, /gratis, /termos, /privacidade e 404: edite `gera.py` e rode `gera.py paginas`.
- Visual: `docs/site.css`. Cadastro, entrar, aluno e pagar usam `docs/sefaz-al/estilo.css`.
- Mudou css ou js? Suba o ?v= nas páginas (V em gera.py; nas páginas de treino, troque direto).
- Regras do Samuel (30/12/2026): TCE-SC só "14 alunos"; sem dados da empresa no rodapé; endereço não é pedido na análise gratuita.
- Voltar ao site antigo: commit 3a3e963.

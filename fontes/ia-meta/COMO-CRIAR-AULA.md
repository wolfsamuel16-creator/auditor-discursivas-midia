# Aula, rodada ou recurso novo no direct (desde 31/12/2026, no lugar do Inrō)

O direct do @auditor_discursivas roda no servidor próprio (ia-meta). As respostas automáticas novas entram por **um arquivo só**: `fontes/ia-meta/aulas.json`, na branch `main`. O servidor relê o arquivo sozinho em até 5 minutos. Ninguém precisa publicar nada.

O repositório é PÚBLICO: aqui só vai texto que o aluno recebe. Nunca nome, @ ou dado de aluno, nunca chave.

## Como fazer
1. `git pull --rebase` e acrescente UM item em `aulas` (não mexa nos outros). Confira com `python3 -m json.tool fontes/ia-meta/aulas.json`.
2. Commit como "Auditor Discursivas bot" (bot@users.noreply.github.com) e `git push origin HEAD:main`.
3. Espere 6 minutos e abra com WebFetch: `https://ia-meta.wolfsamuel16.workers.dev/aulas?p=<PALAVRA>&n=<número qualquer, novo a cada consulta>`
   - `lido: true` e o slug em `no_ar`: está valendo. `palavra` mostra o que cada gatilho envia.
   - slug em `com_erro`: não entrou; corrija o que `erros` diz e repita.
   - `lido: false`: o arquivo está quebrado (JSON). As aulas antigas seguem valendo; corrija já.
4. Só agende o post depois de ver o slug em `no_ar`.

## Modelo
```json
{
  "slug": "trt8",
  "tipo": "aula",
  "concurso": "TRT-8",
  "palavras": ["TRT8"],
  "ate": "2027-02-28",
  "texto": "Oi! Aqui está a sua aula gratuita... (o texto que você escrever eu corrijo de graça) 👇",
  "cartao": { "titulo": "Aula gratuita · TRT-8", "sub": "FCC: método + 1 tema com correção grátis", "botao": "Abrir a aula", "url": "https://auditordiscursivas.com.br/aulas/trt8.pdf" },
  "treino": { "texto": "Já escreveu? É aqui que você manda a foto 👇", "titulo": "TRT-8 · mande a sua resposta", "sub": "1ª correção grátis", "botao": "Quero a minha nota", "url": "https://auditordiscursivas.com.br/trts/?c=trt8" },
  "lembrete": "Oi! Passando para lembrar da sua correção grátis do TRT-8 ✍️ ...",
  "comentario": "Oi! Obrigado pelo interesse 🙌 Separei a sua aula... 👇 Toque em \"Receber a aula\" que eu te mando aqui no direct.",
  "anuncios": ["<id do anúncio na Meta, quando houver>"]
}
```

| Campo | Regra |
|---|---|
| `slug` | minúsculas, números e hífen; não repete |
| `tipo` | `aula`, `rodada` ou `recurso` |
| `palavras` | a palavra-chave e variações; maiúsculas, acento e hífen não importam. Não pode ser palavra já usada |
| `ate` | opcional: último dia em que responde (depois desliga sozinho) |
| `texto` | até 950 caracteres. No comentário, sai depois do toque no botão |
| `comentario` | até 640 caracteres; obrigatório em aula e rodada, não existe em recurso |
| `cartao`, `treino` | título e `sub` até 80 caracteres, `botao` até 20; `url` só do site ou do Drive |
| `treino`, `lembrete`, `anuncios` | opcionais. O lembrete sai 20 h depois, uma vez por pessoa |

O servidor cria sozinho os gatilhos: palavra no direct (e anúncio), comentário em qualquer publicação (com a resposta pública) e resposta a story. Em `recurso`, só comentário e story: no direct quem atende "RECURSO <SIGLA>" é a IA. Em recurso, o cartão aponta para https://auditordiscursivas.com.br/enviar .

## Desligar ou consertar
- `desligar`: lista de slugs ou de números de regra (o `id` que aparece em `palavra`). Ex.: aula cuja prova já passou, antes da campanha de recurso com a mesma sigla.
- Consertar aula antiga (número de regra): ponha os 3 números em `desligar` (direct, comentário e story) e crie o item novo com a mesma palavra.
- Consertar aula deste arquivo: edite o próprio item.

# Como contribuir

O GitHub mostra quem fez cada alteração (aba **Insights > Contributors** e histórico de
commits). Para a contribuição de cada integrante ficar visível, **cada pessoa envia as próprias
alterações com a própria conta**, e não pela conta de outra pessoa.

## 1. Dar acesso aos integrantes (quem criou o repositório faz uma vez)

1. No repositório, vá em **Settings > Collaborators > Add people**.
2. Digite o usuário do GitHub de cada integrante e envie o convite.
3. Cada integrante aceita o convite pelo e-mail ou em github.com/notifications.

## 2. Jeitos de enviar uma alteração

### Pelo site (mais simples)

1. Abra o arquivo no GitHub e clique no **lápis** (Edit), ou use **Add file > Upload files**.
2. Faça a alteração.
3. Em **Commit changes**:
   - escreva o que mudou, por exemplo "Adiciona horários verificados do CAPS de Campinas";
   - escolha **"Create a new branch"**;
   - clique em **Propose changes** e depois em **Create pull request**.
4. Outro integrante revisa e clica em **Merge pull request**.

### Pelo VS Code

1. Clone o repositório: **Controle do Código-Fonte > Clonar repositório**.
2. Altere, faça o **Commit** com uma mensagem clara e depois **Sincronize** (*Sync Changes*).

## 3. Sugestão de divisão de tarefas

Cada item gera commits reais e úteis para o projeto:

| Integrante | Tarefas |
| --- | --- |
| 1 · Dados | Conferir no painel os municípios que aparecem sem CAPS e, se faltar unidade, rodar a coleta de novo ou pela base CSV; preencher `dados/curadoria/horarios.csv` com horários verificados por telefone de unidades de um município-piloto |
| 2 · Frontend | Tirar os prints com o mapa e os gráficos aparecendo (telas de busca e painel) e colocar em `docs/prints/`; ajustes de texto e acessibilidade nas telas em `web/` |
| 3 · Algoritmos e testes | Explicar a KD-tree e o ranking no README; criar testes novos em `tests/` (por exemplo, para um município de fronteira) |
| 4 · Pitch e documentação | Preencher a tabela **Equipe** do README; colocar os links do vídeo e dos slides; revisar as instruções de "Como executar" |

## 4. Boas práticas

- **Uma alteração por commit**, com mensagem no imperativo: "Adiciona...", "Corrige...", "Atualiza...".
- O banco `dados/menteacessivel.db` já vai no repositório, para o app abrir sem coleta. Só envie
  um banco novo quando for **de propósito** (dados atualizados), e avise no commit.
- **Não envie** a pasta `ferramentas/` (o `cloudflared`, de 60 MB) nem pastas `__pycache__`.
  O `.gitignore` já cuida disso pelo VS Code; **pelo site, cuidado ao arrastar pastas**.
- Antes de enviar código, rode os testes: `python -m unittest discover -s tests -t .`
- Use as **Issues** do GitHub para combinar quem faz o quê, e marque a issue no pull request
  (por exemplo, "Resolve #3").

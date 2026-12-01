<p align="center">
  <img src="docs/identidade/logo-horizontal.svg" alt="MenteAcessível SP" width="520">
</p>

<p align="center"><strong>Geolocalizador de serviços públicos de saúde mental no Estado de São Paulo</strong></p>

<p align="center">
  <a href="#como-executar">Como executar</a> ·
  <a href="#prints-do-protótipo">Prints</a> ·
  <a href="#tecnologias">Tecnologias</a> ·
  <a href="#identidade-visual">Identidade visual</a> ·
  <a href="#equipe">Equipe</a>
</p>

---

## O problema

Muita gente em sofrimento psíquico não sabe **onde** procurar ajuda gratuita, **qual** serviço
procurar nem **se precisa de encaminhamento**. Isso vale sobretudo para a população de baixa renda,
que depende do SUS.

A Rede de Atenção Psicossocial (RAPS) tem vários tipos de serviço: UBS, CAPS I, II, III, AD,
infantojuvenil, UPA, pronto-socorro e Unidade de Acolhimento. As informações sobre eles estão
espalhadas entre o cadastro do Ministério da Saúde, sites de prefeituras e o boca a boca.

Além disso, a rede é desigual. São Paulo tem **0,99 CAPS por 100 mil habitantes**, abaixo da média
nacional de **1,33** (Ministério da Saúde, dados de 2022). E **96 municípios paulistas com mais de
15 mil habitantes não têm CAPS habilitado** (COSEMS-SP).

- **Público:**
  - pessoas em sofrimento psíquico;
  - familiares que buscam ajuda;
  - assistentes sociais e agentes de saúde que encaminham pacientes;
  - gestores públicos que planejam a rede.
- **Contexto:** os 645 municípios do Estado de São Paulo.

## A solução

O **MenteAcessível SP** responde, em poucos toques, à pergunta *"onde fica o serviço público de saúde
mental certo para mim, como chego lá e o que preciso levar?"*.

| Para quem procura ajuda | Para quem planeja a rede |
| --- | --- |
| Botão **"Estou em crise"** sempre visível: CVV 188, SAMU 192 e o serviço 24h mais próximo | **Painel** com o indicador oficial de CAPS por 100 mil habitantes, por município e região |
| Busca por **GPS, CEP, endereço, cidade ou nome da unidade** | **Déficit por porte:** quais municípios não têm o CAPS que a população justificaria |
| **Filtros por perfil:** adulto, criança/adolescente, álcool e drogas, crise | **Demanda registrada no app:** onde as pessoas buscam e não encontram serviço perto |
| **Triagem** de 3 perguntas que sugere o tipo de serviço (sem diagnóstico) | |
| **Ficha** com endereço, telefone, turno, documentos e todos os dados oficiais do CNES | |
| **Como chegar** de ônibus/metrô, carro ou a pé, com rota desenhada no mapa | |
| Funciona no **celular**, pode ser instalado como app e guarda a última busca sem internet | |

### Diferencial

| | Mapas genéricos | Busca Saúde (Prefeitura de SP) | Meu SUS Digital | **MenteAcessível SP** |
| --- | --- | --- | --- | --- |
| Foco em saúde mental | Não | Não | Não | **Sim** |
| Indica **qual** serviço procurar para o perfil | Não | Parcial | Não | **Sim** (ranking + triagem) |
| Modo crise (188, 192, serviço 24h) | Não | Não | Não | **Sim** |
| Todo o Estado de SP | Sim | Só a capital | Sim | **Sim** |
| Sem login | Sim | Sim | Não | **Sim** |
| Mostra onde **falta** atendimento | Não | Não | Não | **Sim** |

Os outros serviços dizem onde ficam as unidades. O MenteAcessível também diz **qual procurar**, **o
que fazer numa crise** e **onde a rede é insuficiente**.

## Prints do protótipo

| Início | Resultados | Ficha da unidade | Como chegar |
| --- | --- | --- | --- |
| <img src="docs/prints/01-inicio.png" width="200" alt="Tela inicial"> | <img src="docs/prints/02-resultados.png" width="200" alt="Resultados da busca"> | <img src="docs/prints/03-ficha.png" width="200" alt="Ficha da unidade"> | <img src="docs/prints/04-como-chegar.png" width="200" alt="Como chegar a pé"> |

| Estou em crise | Triagem | Computador |
| --- | --- | --- |
| <img src="docs/prints/05-crise.png" width="200" alt="Aviso de crise"> | <img src="docs/prints/06-triagem.png" width="200" alt="Triagem"> | <img src="docs/prints/07-inicio-computador.png" width="420" alt="Tela inicial no computador"> |

> Os prints foram feitos no **modo demonstração** (unidades fictícias) e sem o mapa de fundo, que
> precisa de internet. Rodando o app, o mapa do OpenStreetMap aparece com os marcadores.

### App rodando no computador, com mapa e gráficos

| Busca: unidades no mapa do estado | Busca: unidades próximas no centro de SP |
| --- | --- |
| <img src="docs/prints/12-busca-mapa-estado.png" width="420" alt="Tela de busca com as unidades marcadas no mapa da região metropolitana de São Paulo"> | <img src="docs/prints/11-busca-mapa-ruas.png" width="420" alt="Tela de busca com a lista de resultados e as unidades próximas no mapa de ruas do centro de São Paulo"> |

| Painel: cobertura de CAPS por município | Painel: regiões e cidades com menor cobertura |
| --- | --- |
| <img src="docs/prints/09-painel-mapa.png" width="420" alt="Mapa do Estado de São Paulo colorido pela cobertura de CAPS de cada município"> | <img src="docs/prints/10-painel-graficos.png" width="420" alt="Gráfico das 20 regiões com menor cobertura e gráfico de população por cobertura dos municípios"> |

## Tecnologias

| Camada | Tecnologia | Por quê |
| --- | --- | --- |
| Backend e API | **Python 3** (só biblioteca padrão: `http.server`, `sqlite3`, `urllib`) | Roda em qualquer computador sem instalar nada além do Python; fácil de ler e avaliar |
| Banco de dados | **SQLite** | Um arquivo, sem servidor; o esquema migra para PostgreSQL/PostGIS quando crescer |
| Busca espacial | **KD-tree 3D** (implementada no projeto) + distância de Haversine | Acha os k vizinhos mais próximos em O(log n), em vez de comparar com todas as unidades |
| Geografia | **Ponto-em-polígono** (ray casting) e centroide (shoelace) | Descobre o município do usuário sem guardar a localização dele |
| Frontend | **HTML, CSS e JavaScript** puros, **PWA** (manifest + service worker) | Leve no celular de entrada e no 4G; instala na tela inicial e funciona offline |
| Mapa | **Leaflet** + **OpenStreetMap** | Gratuito e aberto, sem chave de API |
| Gráficos | **Chart.js** | Painel com barras, dispersão e linha |
| Rotas | **OSRM** (OpenStreetMap/FOSSGIS) para carro e a pé; Google Maps e Moovit para transporte público | Rota calculada no app sem custo; transporte público aberto onde há horários reais |
| Endereços | **ViaCEP** e **Nominatim** | CEP e endereço viram coordenadas, gratuitamente |
| Acesso pelo celular | **Cloudflare Tunnel** | Link HTTPS temporário, necessário para o GPS do celular |
| Testes | **unittest** (72 testes) | Cobrem os algoritmos, a coleta, a API e as regras de completude |

## Bases de dados públicas

| Base | O que usamos |
| --- | --- |
| **CNES**, Cadastro Nacional de Estabelecimentos de Saúde ([Portal de Dados Abertos do SUS](https://dadosabertos.saude.gov.br/dataset/cnes-cadastro-nacional-de-estabelecimentos-de-saude)) | Todas as UBS, postos, UPAs, prontos-socorros, hospitais, CAPS, Unidades de Acolhimento e ambulatórios de saúde mental de SP, com todos os campos do cadastro |
| **IBGE, Censo 2022** ([API de agregados](https://servicodados.ibge.gov.br/api/docs/agregados)) | População por município, para o indicador de cobertura |
| **IBGE, malhas territoriais** ([API de malhas](https://servicodados.ibge.gov.br/api/docs/malhas)) | Contorno dos 645 municípios, para o mapa do painel e para saber em que cidade a pessoa está |
| **IBGE, localidades** | Nomes dos municípios e regiões imediatas |

<a id="como-executar"></a>

## Como executar

### Jeito mais fácil (Windows)

Instale o [Python](https://www.python.org/downloads/) marcando **"Add python.exe to PATH"** e dê dois cliques, nesta ordem:

1. `1_BAIXAR_DADOS.bat`: baixa os dados (uma vez; de 10 a 30 min).
2. `2_ABRIR_NO_COMPUTADOR.bat`: abre o app no navegador.
3. `3_ABRIR_NO_CELULAR.bat`: link https + QR code para o celular.

O passo a passo resumido está em `COMO RODAR.txt`.

### Modo demonstração (dados fictícios)

Para apresentar sem baixar os dados reais, por exemplo se o servidor do governo estiver fora do ar,
dê dois cliques em **`0_MODO_DEMONSTRACAO.bat`**, ou rode:

```bash
python -m etl.demo
python -m app.servidor --demo      # ou: python -m app.celular --demo
```

O modo demonstração:
- cria `dados/demo.db` com unidades **fictícias**, todas com nome começando por `[DEMO]`;
- usa municípios, população e mapa reais do IBGE quando há internet;
- mostra um aviso amarelo em todas as telas;
- nunca altera o banco real.

### Pelo VS Code

**Pré-requisito:** Python 3.10 ou mais novo ([python.org](https://www.python.org/downloads/)).
No Windows, marque a opção "Add Python to PATH" na instalação.

1. Extraia o zip e abra a pasta `menteacessivel-sp` no VS Code (**Arquivo > Abrir Pasta**).
2. Aceite instalar as extensões recomendadas (Python e Debugger).
3. Abra o painel **Executar e Depurar** (Ctrl+Shift+D) e rode, nesta ordem:
   - **1. Coletar dados (CNES + IBGE):** baixa e prepara os dados de SP. Leva alguns
     minutos, porque a API do CNES entrega 20 registros por vez e são milhares de UBS.
   - **2. Rodar o servidor:** depois abra <http://127.0.0.1:8000> no navegador.
     Essa é a tela inicial; a busca com o mapa fica em <http://127.0.0.1:8000/buscar>.
4. Para rodar os testes: **3. Rodar os testes**, ou a aba **Testes** (ícone de frasco).

Também dá para usar o terminal do VS Code (Ctrl+`):

```bash
python -m etl.coletar          # 1. baixa CNES + IBGE e cria dados/menteacessivel.db
python -m app.servidor         # 2. sobe o site em http://127.0.0.1:8000
python -m unittest discover -s tests -t . -v   # testes
```

> No macOS/Linux, use `python3` no lugar de `python`.

#### Fonte do CNES

Por padrão, a coleta baixa o **arquivo completo do CNES**:

- é o `cnes_estabelecimentos_csv.zip`, que o Ministério da Saúde atualiza no Portal de Dados Abertos do SUS;
- vem tudo de uma vez, sem paginação;
- se a conexão cair, o download continua de onde parou;
- o arquivo é reaproveitado por 7 dias.

Se o arquivo não puder ser usado, a coleta passa sozinha para a API.

- `python -m etl.coletar --fonte api`: força o uso da API.
- `python -m etl.coletar --recomecar`: baixa tudo de novo.

#### Se a coleta parar com erro 503 (só na API)

A API do Ministério da Saúde às vezes fica sobrecarregada e responde
`503 Service Unavailable`. A coleta lida com isso assim:

- **Repete** cada pedido com espera crescente (2, 4, 8, 16, 30 s).
- **Salva o progresso** a cada página em `dados/brutos/cnes_progresso_*.json`.
  Se parar, rode `python -m etl.coletar` de novo: ele continua de onde parou.
  No mesmo mês, os tipos já completos não são baixados de novo.
- **Pula só o registro com defeito** quando uma página específica sempre falha.

Opções:

- `python -m etl.coletar --sem-ubs`: baixa só CAPS e pronto atendimento, bem mais rápido.
  As UBS são milhares e são a parte demorada.
- `python -m etl.coletar --recomecar`: descarta o progresso e baixa tudo de novo.

#### Se a API do CNES estiver fora do ar

Use a base completa do CNES em CSV:

1. No site do CNES (cnes.datasus.gov.br), em **Serviços > Download**, baixe
   `BASE_DE_DADOS_CNES_AAAAMM.ZIP`.
2. Extraia o zip em `dados/cnes_csv/`.
3. Rode `python -m etl.coletar --cnes-csv dados/cnes_csv` (ou a configuração **1b** no VS Code).

Para recriar o banco sem baixar nada de novo (por exemplo, depois de editar a curadoria),
rode `python -m etl.coletar --somente-carregar`.

---

### Usar no celular

Rode **um comando só** (com o computador ligado):

```
python -m app.celular
```

No VS Code, também dá para usar **"0. Abrir no celular"** no painel Executar e Depurar.

O comando faz três coisas:

1. Liga o servidor.
2. Cria um link **HTTPS** temporário com o Cloudflare Tunnel (gratuito, sem cadastro).
   - Na primeira vez, pergunta se pode baixar o programa `cloudflared` (cerca de 60 MB,
     do GitHub oficial da Cloudflare) para a pasta `ferramentas/`.
   - O link funciona no 4G, não precisa mexer no Firewall e libera o GPS do celular.
3. Abre no computador a página `http://127.0.0.1:8000/celular`, com um **QR code**.

No Android:

1. Aponte a **câmera** (ou o Google Lens) para o QR code e toque no link.
2. Se der erro, espere 20 segundos e recarregue: o link leva um tempinho para ativar.
3. Para instalar, toque no menu **⋮ > Instalar app** no Chrome.

Cuidados:

- O link muda a cada execução.
- O link para de funcionar quando você fecha o terminal.
- Qualquer pessoa com o link consegue abrir o app: use para testes.

#### Se não funcionar

| Problema | Solução |
| --- | --- |
| "A porta 8000 já está em uso" | Feche o outro servidor (Ctrl+C) ou rode `python -m app.celular --porta 8001` |
| Não gera o link HTTPS | Verifique a internet do computador. Antivírus ou rede da faculdade/empresa podem bloquear o Cloudflare; use a alternativa por Wi-Fi |
| Celular mostra erro do Cloudflare | Espere 20–30 segundos e recarregue |
| Alternativa por Wi-Fi não abre | Celular e computador precisam estar na **mesma** Wi-Fi (não a de convidados). Libere a porta no Firewall com o comando que o terminal mostra, num PowerShell **como administrador** |

Só pela Wi-Fi, sem link HTTPS: `python -m app.celular --sem-tunel`. Nesse caso o GPS não
funciona, mas a busca por CEP ou cidade funciona.

#### Instalar na tela inicial

- **Android (Chrome):** menu **⋮ > Instalar app**, ou o botão **Instalar no celular** no menu do app.
- **iPhone (Safari):** **Compartilhar > Adicionar à Tela de Início**.

---

## Detalhes dos dados

| Fonte | O que vem dela | Como é obtida |
| --- | --- | --- |
| CNES (Ministério da Saúde) | Todas as unidades da rede em SP, com **todos os campos do cadastro** (tipos na tabela abaixo) | **Arquivo completo** `cnes_estabelecimentos_csv.zip` do Portal de Dados Abertos do SUS (padrão); API de dados abertos como reserva; ou a base do DATASUS em CSV |
| IBGE – Localidades | 645 municípios de SP, região imediata e intermediária | `servicodados.ibge.gov.br/api/v1/localidades` |
| IBGE – Censo 2022 | População residente por município (tabela 4709) | `servicodados.ibge.gov.br/api/v3/agregados` |
| IBGE – Malhas | Polígonos dos municípios (GeoJSON) | `servicodados.ibge.gov.br/api/v3/malhas` |
| Curadoria própria | Horários verificados e documentos exigidos | `dados/curadoria/*.csv` |

No navegador, endereços são localizados pelo **ViaCEP** e pelo **Nominatim**
(OpenStreetMap). O mapa de fundo é do OpenStreetMap.

### Quais unidades entram (completude)

| Tipo no CNES | Código | Entra no app |
| --- | --- | --- |
| Posto de saúde | 1 | Todos |
| Centro de saúde / UBS / USF | 2 | Todos |
| Unidade mista | 15 | Todas |
| Pronto atendimento / UPA | 73 | Todos (menos os privados sem SUS) |
| Pronto-socorro geral e especializado | 20, 21 | Todos (menos os privados sem SUS) |
| Hospital geral | 5 | Todos (menos os privados sem SUS) |
| CAPS (todas as modalidades) | 70 | Todos |
| Unidade de Acolhimento (regime residencial) | 78 | Todas |
| Hospital especializado, clínica especializada, policlínica, hospital-dia | 7, 36, 4, 62 | Só os de saúde mental (pelo nome: "saúde mental", "psiquiatria", "psicossocial", "álcool e drogas"...) |

**Nenhuma unidade some sem registro.** Cada estabelecimento lido tem um de dois destinos:

- **Entra no app.** Unidades sem coordenada ficam no centro da cidade, ou aparecem só
  na busca por nome. Unidades com código de município errado têm a cidade descoberta
  pela localização.
- **Vai para `dados/relatorio_coleta.csv`**, com o motivo:
  - desativada no CNES;
  - privada e sem SUS;
  - tipo amplo sem relação com saúde mental;
  - registro repetido.

No final, o programa confere a soma (lidos = no app + excluídos) e para com erro se
ela não fechar. Os ajustes também vão para o relatório.

**Todas as informações são mantidas:** cada unidade guarda todos os campos originais
do CNES. Eles aparecem na ficha, em "Mais informações do CNES".

### Curadoria (o que o CNES não tem)

- `dados/curadoria/horarios.csv`: horários verificados por telefone. Uma linha por
  dia e faixa, com `dia_semana` de 0 (segunda) a 6 (domingo). Exemplo:
  `1234567;0;08:00;17:00;Acolhimento até 16h;2026-11-10`
- `dados/curadoria/documentos.csv`: documentos padrão (`chave = padrao`) ou
  específicos de uma unidade (`chave = código CNES`).

Depois de editar, rode `python -m etl.coletar --somente-carregar` e reinicie o servidor.

---

## Como funciona por dentro

```
dados públicos ──► etl/ (coleta, limpeza, classificação) ──► SQLite ──► app/servidor.py (API) ──► web/ (PWA + painel)
```

| Pasta/arquivo | Papel |
| --- | --- |
| `etl/fonte_cnes_api.py` | Pagina a API do CNES; detecta sozinho se `offset` conta itens ou páginas |
| `etl/fonte_cnes_csv.py` | Importador alternativo da base CSV |
| `etl/fonte_ibge.py` | Municípios, população (com plano B na estimativa anual) e malha |
| `etl/carregar.py` | Converte o código de município de 6 para 7 dígitos, corrige coordenadas trocadas ou fora do município e grava no banco |
| `app/classificacao.py` | Deduz a modalidade do CAPS (I, II, III, AD, AD III, IJ) pelo nome e pelo turno |
| `app/kdtree.py` | **KD-tree 3D** para os k vizinhos mais próximos |
| `app/geo.py` | Haversine, **ponto-em-polígono** (ray casting) e centroide (shoelace) |
| `app/busca.py` | Busca em duas etapas e busca textual tolerante a erros |
| `app/cobertura.py` | Indicador oficial CAPS/100 mil hab. e déficit por porte |
| `app/rotas.py` | Rotas de carro e a pé (OSRM), tradução das instruções e links de transporte público |
| `app/servidor.py` | API REST e arquivos estáticos (`http.server`) |
| `app/celular.py` | Comando que abre o app no celular (túnel HTTPS + QR code) |
| `web/inicio.html` | Menu inicial |
| `web/index.html` + `app.js` | Busca, mapa, ficha e "Como chegar" (`/buscar`) |
| `web/painel.html` + `painel.js` | Painel de cobertura (`/painel`) |
| `web/` (demais) | Estilo, PWA (manifest, service worker, ícones) e "Sobre" |

### Algoritmo de busca

1. **Candidatos (k-NN):** cada unidade vira um vetor 3D na esfera unitária. A
   distância em linha reta entre vetores cresce junto com a distância real sobre a
   Terra, então uma KD-tree comum acha os vizinhos exatos em cerca de O(log n), em
   vez de comparar com todas as unidades. A busca só aceita unidades compatíveis
   com o perfil e amplia o raio (30 → 60 → 120 → 250 km) até achar pelo menos 3.
2. **Ranking:** `S = 0,40·compatibilidade + 0,35·(1 − d/dmax) + 0,15·aberto_agora + 0,10·mesmo_município`.
   Os pesos ficam em `app/config.py`.
3. **Município do usuário:** ponto-em-polígono sobre a malha do IBGE, com
   pré-filtro por caixa envolvente. Só o código do município é registrado, nunca a
   coordenada.

### Indicador de cobertura (Ministério da Saúde)

`(0,5×CAPS I + CAPS II + CAPSi + CAPS AD + 1,5×(CAPS III + CAPS AD III)) ÷ população × 100.000`

| Faixa | Classificação |
| --- | --- |
| acima de 0,70 | Muito boa |
| 0,50 a 0,70 | Boa |
| 0,35 a 0,49 | Regular/baixa |
| 0,20 a 0,34 | Baixa |
| abaixo de 0,20 | Insuficiente/crítica |

O déficit por porte usa os parâmetros de implantação: acima de 15 mil hab., CAPS I;
acima de 70 mil, CAPS II, AD e i; acima de 150 mil, CAPS III e AD III.

### API

| Rota | Descrição |
| --- | --- |
| `GET /api/unidades/proximas?lat=&lon=&perfil=&limite=` | Ranking das unidades mais indicadas |
| `GET /api/unidades/busca?q=&municipio=&perfil=` | Busca por nome ou bairro |
| `GET /api/unidades/{cnes}` | Ficha completa |
| `GET /api/unidades/caps` | Todos os CAPS, para a camada do mapa |
| `GET /api/municipios` | Municípios com centro e população |
| `GET /api/cobertura` | Indicadores por município, região e estado |
| `GET /api/malha` | GeoJSON dos municípios |
| `GET /api/demanda` | Buscas registradas (anônimas) |
| `POST /api/reportes` | `{"cnes", "tipo", "texto"}` para reportar erro |
| `GET /api/rota?cnes=&modo=&lat=&lon=` | Rota até a unidade. `modo`: `transporte`, `carro` ou `a_pe` |
| `GET /api/status` | Situação do banco e data dos dados |

Perfis válidos: `todos`, `adulto`, `infantojuvenil`, `alcool_drogas`, `crise`.

### Atalhos da tela de busca

O menu inicial abre a busca com parâmetros na URL:

| Parâmetro | Efeito |
| --- | --- |
| `perfil=adulto` | Já marca o perfil escolhido |
| `acao=localizacao` | Pede o GPS e busca na hora |
| `q=01310-100` | Busca o CEP, endereço ou cidade informado |
| `triagem=1` | Abre as 3 perguntas da triagem |
| `tipos=1` | Abre a explicação "O que é um CAPS?" |
| `crise=1` | Abre o aviso de crise |

Exemplo: `/buscar?perfil=infantojuvenil&acao=localizacao`.

---

## Privacidade (LGPD)

- Sem login, nome ou CPF.
- A localização é usada na requisição e descartada.
- O banco guarda só o município, o perfil, a hora arredondada e se havia serviço perto.
- As respostas da triagem ficam só no navegador.
- Os reportes pedem para não incluir dados pessoais e têm limite de 500 caracteres.
- No "Como chegar" de carro ou a pé, o ponto de partida é enviado pelo nosso servidor ao
  routing.openstreetmap.de, sem identificar a pessoa. A rota fica só num cache em memória.

## Limitações conhecidas

- A **modalidade do CAPS** vem do nome cadastrado. Nomes fora do padrão viram
  "CAPS (modalidade não identificada)", com peso 1 no indicador. Para precisão total,
  cruze com as habilitações do CNES (próximo passo sugerido).
- **Horários** não verificados são estimados pelo turno do CNES e aparecem como
  "provavelmente aberto".
- Unidades **sem coordenada** no CNES ficam no centro do município, com aviso na ficha.
- A agregação regional usa as **regiões imediatas do IBGE**. Para usar as regiões de
  saúde (DRS), preencha a coluna `regiao_saude` da tabela `municipio`.
- **Rotas de carro e a pé** usam o servidor comunitário da FOSSGIS. Ele é gratuito,
  mas sem garantia de funcionamento, e sua política proíbe uso pesado. Se cair, o app
  oferece os links do Google Maps e do Waze. Para muitos usuários, rode um OSRM próprio
  ou contrate um serviço de rotas.
- O tempo de carro não considera o trânsito, e o **transporte público** depende do
  Google Maps ou do Moovit (não há serviço gratuito sem chave para calcular dentro do app).
- O servidor `http.server` é bom para desenvolvimento e piloto. Para produção, use
  um servidor WSGI/ASGI atrás de HTTPS.

## Próximos passos sugeridos

1. Cruzar com o arquivo de habilitações do CNES (HB) para confirmar a modalidade dos CAPS.
2. Usar o tempo de trajeto (a pé ou de transporte) no ranking, e não só a distância em linha reta.
3. Migrar para PostgreSQL + PostGIS quando houver vários usuários simultâneos.
4. Tela de moderação dos reportes colaborativos.
5. Revisão do conteúdo de crise por profissional de saúde mental antes de publicar.


## Identidade visual

| Logo | Fundo escuro | Ícone do app |
| --- | --- | --- |
| <img src="docs/identidade/logo-horizontal.svg" width="300" alt="Logo"> | <img src="docs/identidade/logo-horizontal-fundo-escuro.svg" width="300" alt="Logo em fundo escuro"> | <img src="web/icone-192.png" width="72" alt="Ícone"> |

- **Símbolo:** um **pino de mapa** (localização) com um **broto** dentro (cuidado, crescimento,
  recuperação). Evita os clichês de saúde mental, como cérebro ou cabeça. A folha amarela é o ponto
  de esperança.
- **Tipografia:** **Inter** (Google Fonts, gratuita). Display ExtraBold no logo e títulos, SemiBold em
  botões, Regular no texto. É muito legível em tela pequena e tem acentuação completa.
- **Paleta:**

<img src="docs/identidade/paleta.svg" alt="Paleta de cores" width="760">

<img src="docs/identidade/tipografia.svg" alt="Tipografia" width="640">

Os arquivos ficam em [`docs/identidade/`](docs/identidade/): SVG para impressão e slides, PNG
para redes sociais. Para regerá-los, rode `python docs/identidade/gerar_identidade.py`.

## Estrutura do projeto

```
menteacessivel-sp/
├── 0_MODO_DEMONSTRACAO.bat     # dados fictícios, para apresentar sem baixar nada
├── 1_BAIXAR_DADOS.bat          # coleta real: CNES + IBGE
├── 2_ABRIR_NO_COMPUTADOR.bat
├── 3_ABRIR_NO_CELULAR.bat      # link HTTPS + QR code
├── app/                        # backend: API, busca, algoritmos, indicadores
├── etl/                        # coleta e tratamento dos dados públicos
├── web/                        # telas: início, busca, painel, PWA
├── tests/                      # 72 testes automáticos
├── dados/curadoria/            # horários e documentos verificados manualmente
└── docs/                       # identidade visual, prints, roteiros
```

## Testes

```bash
python -m unittest discover -s tests -t . -v
```

Os testes cobrem:
- a KD-tree, comparada com uma busca exaustiva;
- o ponto-em-polígono;
- a classificação de todos os tipos de unidade;
- o ranking por perfil;
- o indicador oficial de cobertura;
- a coleta (com o servidor do governo simulado, inclusive quedas e retomada);
- a conferência de que nenhuma unidade some sem registro;
- as rotas;
- a API;
- o acesso pelo celular;
- o modo demonstração.

## Apresentação

- [Roteiro do pitch (5 min)](docs/roteiro-pitch.md)
- [Roteiro do vídeo de demonstração (3 min)](docs/roteiro-video.md)

## Equipe

| Integrante | GitHub | Papel no projeto |
| --- | --- | --- |
| [NOME 1] | [@usuario1] | [ex.: coleta de dados e backend] |
| [NOME 2] | [@usuario2] | [ex.: frontend e identidade visual] |
| [NOME 3] | [@usuario3] | [ex.: algoritmos de busca e testes] |
| [NOME 4] | [@usuario4] | [ex.: painel analítico, pitch e documentação] |

Como cada integrante contribui no repositório: [CONTRIBUINDO.md](CONTRIBUINDO.md).

## Fontes dos números citados

- Ministério da Saúde, [Dados da Rede de Atenção Psicossocial (RAPS)](https://www.gov.br/saude/pt-br/acesso-a-informacao/acoes-e-programas/caps/raps/arquivos/dados-da-rede-de-atencao-psicossocial-raps.pdf/): CAPS habilitados por UF e indicador por 100 mil hab. (SP: 0,99).
- Gazeta de São Paulo, [9 em cada 10 cidades têm menos de um psicólogo por mil habitantes no SUS](https://www.gazetasp.com.br/cotidiano/9-em-cada-10-cidades-tem-menos-de-um-psicologo-por-mil-habitantes-no/): média nacional de 1,33 CAPS por 100 mil hab. (dados de 2022 do Ministério da Saúde).
- COSEMS-SP, [Rede de Atenção Psicossocial e Reforma Psiquiátrica brasileira](https://www.cosemssp.org.br/wp-content/uploads/2024/05/CURSO-04-NELI-MARIA-CASTRO-DE-ALMEIDA.pdf): municípios paulistas sem CAPS.
- Agência Gov, [3.158 CAPS na rede pública](https://agenciagov.ebc.com.br/noticias/202610/especialistas-alertam-perigos-saude-mental-disfarcados-de-novidade).

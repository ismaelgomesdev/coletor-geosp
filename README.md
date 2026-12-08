# coletor-geosp

Coletor em Python de dados geoespaciais abertos do município de São Paulo (IBGE 3550308). Baixa os dados,
trata, recorta pelo limite municipal, carrega no PostGIS e publica no GeoServer pela API REST.
Projeto de pesquisa voluntária no Insight Data Science Lab (UFC), outubro a dezembro de 2026.

Este README é também o manual de execução e atualização.

## Camadas

São 12 camadas de três fontes oficiais, todas configuradas em `config/fontes.yaml`:

| camada | fonte | origem |
|---|---|---|
| `limite_municipal` | IBGE | malha municipal 2024 de SP, filtrada por `CD_MUN = 3550308` |
| `setores_censitarios` | IBGE | malha de setores do Censo 2022 de SP, filtrada e recortada |
| `distritos` | GeoSampa | WFS `geoportal:distrito_municipal` |
| `subprefeituras` | GeoSampa | WFS `geoportal:subprefeitura` |
| `logradouros` | GeoSampa | WFS `geoportal:segmento_logradouro` |
| `zoneamento` | GeoSampa | WFS `geoportal:perimetro_zona_lei_18177_24` |
| `escolas` | GeoSampa | WFS `geoportal:equipamento_educacao_rede_publica` |
| `ubs_unidades_saude` | GeoSampa | WFS `geoportal:equipamento_saude_ubs_posto_centro` |
| `parques` | GeoSampa | WFS `geoportal:GEOSAMPA_cadparcs_parque_unidade_conservacao` |
| `hidrografia` | GeoSampa | WFS `geoportal:drenagem` |
| `paradas_onibus` | SPTrans | GTFS estático, `stops.txt` |
| `trajetos_onibus` | SPTrans | GTFS estático, `shapes.txt` com `trips.txt` e `routes.txt` |

## Como funciona

Cada camada passa pelas mesmas etapas:

1. baixa a fonte (ZIP do IBGE, WFS do GeoSampa, GTFS da SPTrans ou arquivo local), com retentativas e hash SHA-256
2. filtra por atributo quando precisa (ex.: `CD_MUN = 3550308`)
3. padroniza os nomes das colunas, reprojeta para EPSG:31983 e repara geometrias
4. recorta (fonte com outros municípios) ou filtra (fonte já municipal) pelo limite e remove duplicados;
   na filtragem, o que passa da tolerância (um rio ou parque que segue para o vizinho) é cortado no limite
5. confere se alguma feição ficou fora do limite e se a contagem e a área fazem sentido
6. grava um GeoPackage em `dados/processado/` e carrega no PostGIS
7. gera o metadado em `catalogo/` e registra a operação em `logs/operacoes.jsonl` e na tabela `meta.coletas`
8. cadastra workspace, datastore, estilo e camada no GeoServer e testa WMS GetMap e WFS GetFeature

A carga no PostGIS usa uma tabela temporária. Ela só toma o lugar da tabela publicada depois de conferida
(contagem, geometrias válidas e SRID), e a versão anterior fica em `<camada>__anterior`. Se qualquer etapa
falhar, a camada que já estava publicada continua como estava.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # trocar as senhas
docker compose up -d             # PostGIS 16 + 3.4 e GeoServer 2.26.2
```

O compose cria o banco, os schemas `sp` e `meta` e o usuário somente leitura `geoserver_ro`, que o
GeoServer usa para ler as tabelas. Dentro da rede do compose o GeoServer enxerga o banco como `postgis`,
por isso o `.env.example` traz `GEOSERVER_PG_HOST=postgis` e `GEOSERVER_PG_PORT=5432`.

Para usar um PostgreSQL ou um GeoServer que já existam, aponte as variáveis do `.env` para eles. No banco,
rode `db/init/01_postgis.sql` e crie o usuário de leitura:

```sql
CREATE ROLE geoserver_ro LOGIN PASSWORD '...';
GRANT CONNECT ON DATABASE geosp TO geoserver_ro;
```

O `ambiente --preparar` (abaixo) dá as permissões de leitura no schema `sp`.

## Carregar os dados a partir do dump

Quem quiser os dados sem refazer a coleta pode baixar o dump do banco na página de
[releases](https://github.com/ismaelgomesdev/coletor-geosp/releases). O arquivo `geosp_sp_20261208.dump`
(cerca de 112 MB, formato `pg_dump -Fc`) foi gerado em 08/12/2026 e traz as 12 camadas coletadas em
22/11/2026 (schema `sp`) e o registro das coletas (schema `meta`).

Faça a instalação acima, salve o dump na pasta do projeto e rode:

```bash
docker compose up -d
docker cp geosp_sp_20261208.dump geosp-postgis:/tmp/geosp.dump
docker exec geosp-postgis sh -c 'pg_restore -U $POSTGRES_USER -d $POSTGRES_DB --clean --if-exists --no-owner --no-privileges /tmp/geosp.dump'
python -m coletor publicar                   # permissões, workspace, datastore, estilos e camadas no GeoServer
python -m coletor auditar --sem-geoserver    # confere contagem, SRID, geometrias e limite no banco
```

O `pg_restore` substitui o que houver nos schemas `sp` e `meta`. Aguardar o GeoServer terminar de subir antes
do `publicar`. As camadas podem ser vistas em `http://localhost:8080/geoserver`, no visualizador de camadas.

Os dados mantêm as licenças das fontes: IBGE, Prefeitura do Município de São Paulo / SMUL (GeoSampa) e SPTrans.

## Uso

```bash
python -m coletor ambiente --preparar        # confere PostGIS e GeoServer, cria schemas, permissões, workspace e datastore
python -m coletor fontes                     # lista as camadas do fontes.yaml
python -m coletor descobrir --filtro ubs     # typeNames do WFS do GeoSampa
python -m coletor executar limite_municipal  # uma camada (o limite sempre roda primeiro)
python -m coletor executar --todas           # todas as camadas ativas
python -m coletor executar --todas --so-se-mudou     # só reprocessa o que mudou na fonte
python -m coletor executar --todas --sem-banco       # só baixa e trata, grava o GeoPackage
python -m coletor executar --todas --sem-publicar    # carrega no PostGIS e não publica
python -m coletor auditar                    # confere todas as camadas no banco e no GeoServer
python -m coletor publicar                   # publica no GeoServer o que já está no banco, sem baixar
python -m coletor restaurar zoneamento       # volta a versão anterior de uma camada
python -m coletor verificar ubs_unidades_saude       # testa WMS e WFS de uma camada publicada
python -m coletor inspecionar arquivo.shp    # CRS, colunas e amostra de um arquivo
python -m coletor catalogo                   # gera catalogo/catalogo_metadados.csv e .md
```

Pastas geradas: `dados/bruto/`, `dados/processado/`, `catalogo/`, `logs/`.
O código de saída é 1 se alguma camada falhar.

As camadas publicadas ficam no workspace `sp_municipio`, por exemplo
`http://localhost:8080/geoserver/sp_municipio/wms` e `.../sp_municipio/wfs`. No QGIS é só adicionar uma
conexão WMS ou WFS com esse endereço.

## Atualização

Para atualizar uma camada é só rodar de novo. O cadastro no GeoServer cria o que não existe e atualiza o que
existe, e a tabela é trocada inteira, então não duplica registro.

Com `--so-se-mudou` o coletor baixa a fonte, compara o SHA-256 com o da última coleta que deu certo
(`meta.coletas`) e, se for igual, não mexe na camada. Na saída aparece `[IGUAL]` e a tabela `meta.coletas`
ganha uma linha com status `sem_mudanca`. É o modo indicado para a execução periódica.

Cada camada tem um campo `periodicidade` no `fontes.yaml` com a frequência que o órgão informa. Como as
frequências variam (anual, quando necessário, sem calendário), a rotina roda toda semana e o
`--so-se-mudou` evita retrabalho.

Exemplo de cron, todo domingo às 3h:

```
0 3 * * 0  cd /caminho/coletor-geosp && .venv/bin/python -m coletor executar --todas --so-se-mudou >> logs/cron.log 2>&1
```

No Windows, pelo Agendador de Tarefas:

```
schtasks /Create /TN coletor-geosp /SC WEEKLY /D SUN /ST 03:00 /TR "cmd /c cd /d C:\caminho\coletor-geosp && .venv\Scripts\python -m coletor executar --todas --so-se-mudou >> logs\cron.log 2>&1"
```

## Falhas e recuperação

- Erros de rede e respostas 429/5xx são repetidos até 4 vezes com espera crescente. Erros 4xx falham na hora.
- Se a URL oficial de um download falhar e a camada tiver `url_espelho`, o coletor tenta o espelho e anota
  isso no catálogo (hoje só o GTFS da SPTrans tem espelho, a cópia do mesmo feed na Mobility Database).
- No WFS do GeoSampa há uma pausa entre as páginas (`wfs_pausa_s`), porque o servidor bloqueia rajadas.
- Qualquer falha (download, QC, carga, GeoServer) deixa a camada publicada como estava e fica registrada
  com a etapa em `logs/operacoes.jsonl` e em `meta.coletas`.
- Se uma versão nova passou pelas conferências mas está errada, `python -m coletor restaurar <camada>`
  volta a `<camada>__anterior` e recalcula a extensão no GeoServer. Rodar de novo desfaz a restauração.

## Auditoria

`python -m coletor auditar` passa por todas as camadas ativas e confere, no PostGIS, a contagem, o SRID, as
geometrias inválidas e quantas feições estão fora do limite municipal (com a mesma tolerância do recorte),
e no GeoServer se o WFS publica o mesmo número de feições do banco e se o WMS devolve imagem. O resultado vai
para `logs/auditoria_<data>.json`.

## Cadastrar uma fonte ou camada

Tudo fica em `config/fontes.yaml`. Copie um bloco de `camadas`, troque o `id` (letras minúsculas, números e `_`)
e preencha:

| campo | para que serve |
|---|---|
| `tipo_acesso` | `download_zip`, `download_arquivo`, `wfs`, `gtfs` ou `arquivo_local` |
| `url`, ou `wfs_url` + `type_name` | de onde vêm os dados |
| `url_espelho` | opcional, usado se a `url` falhar |
| `wfs_versao` | `1.0.0` baixa tudo de uma vez; `2.0.0` baixa paginado (melhor para camada grande) |
| `wfs_pagina` | feições por página no WFS 2.0 (padrão 5000; menor para camada pesada) |
| `gtfs_arquivo` | `stops.txt` (pontos) ou `shapes.txt` (linhas) |
| `geometria` | `ponto`, `linha` ou `poligono` |
| `cobertura_fonte` | `ampla` (o arquivo tem outros municípios, então recorta) ou `municipal` (só filtra) |
| `filtro_atributo` | ex.: `{atributo: CD_MUN, valor: "3550308"}` |
| `chave_unica` | colunas (já em snake_case) que identificam um registro, para tirar duplicados |
| `campo_atualizacao` | coluna com a data de atualização do órgão; a maior data vai para o catálogo |
| `min_registros`, `max_registros`, `area_km2_esperada` | conferência de qualidade |
| `data_referencia`, `periodicidade`, `url_metadados` | vão direto para o catálogo |
| `estilo` | cores e espessuras do SLD |
| `ativa: true` | só assim o `--todas` roda a camada |

Uma fonte nova entra no bloco `fontes`, com órgão, portal, licença e atribuição. O arquivo é validado ao
carregar, então uma camada ativa sem URL ou typeName dá erro logo.

Para achar o typeName de uma camada do GeoSampa: `python -m coletor descobrir --filtro <palavra>`. Para ver
as colunas de um arquivo antes de cadastrar: `python -m coletor inspecionar <arquivo>`.

## Testes

```bash
pytest -q
```

São 57 testes. Seis precisam de um PostGIS de teste e são pulados se ele não estiver configurado:

```bash
TEST_PG_HOST=localhost TEST_PG_PORT=5432 TEST_PG_DB=geosp_teste TEST_PG_USER=coletor TEST_PG_PASSWORD=... pytest -q
```

Esses testes criam e apagam o schema `sp_teste` e esvaziam `meta.coletas`, então use um banco separado
(ex.: `CREATE DATABASE geosp_teste` com a extensão postgis). A API do GeoServer é testada contra um servidor
HTTP falso; o teste com o GeoServer real é o `auditar` depois de uma execução completa.

## Limitações

- O limite usado como máscara é o do IBGE. Os limites do IBGE e da Prefeitura não coincidem exatamente,
  por isso as camadas da Prefeitura são filtradas com tolerância de 500 m em vez de recortadas (a maior
  diferença medida entre os dois limites foi de 402 m, no distrito de Marsilac).
- Os estilos são SLD simples, um por camada, sem rótulos.
- Os termos de uso do GTFS da SPTrans não puderam ser lidos (a página de desenvolvedores bloqueia acesso
  automatizado); o download em si é público.

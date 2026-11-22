# Catálogo de fontes

Recorte do projeto: município de São Paulo, código IBGE 3550308, CRS final EPSG:31983 (SIRGAS 2000 / UTM 23S,
o mesmo do GeoSampa). Levantamento iniciado em outubro e fechado em novembro de 2026.

O catálogo de metadados de cada camada (dicionário de atributos, regras de transformação, hash da fonte,
datas) é gerado pelo coletor em `catalogo/catalogo_metadados.csv` e `.md`. Este arquivo resume as fontes e
as escolhas feitas.

## Resumo

| fonte | órgão | camadas usadas | acesso | licença |
|---|---|---|---|---|
| GeoSampa | Prefeitura de SP, SMUL/Geoinfo | 8 | WFS público, metadados no GeoNetwork (CSW) | uso livre com crédito à Geoinfo/SMUL |
| IBGE Geociências | IBGE | 2 | download por UF no geoftp | uso livre com citação do IBGE |
| SPTrans Desenvolvedores | SPTrans | 2 | GTFS estático, download direto | termos não lidos (ver abaixo) |
| Portal de Dados Abertos da Prefeitura | Prefeitura de SP | 0 | CKAN | não foi preciso; não tem o GTFS |

## GeoSampa

WFS: `http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs` (490 camadas no GetCapabilities em
22/11/2026). Os metadados ISO de cada camada foram consultados pelo CSW do GeoNetwork
(`https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/por/csw`); a API de busca JSON do
GeoNetwork pede token CSRF e não serve para acesso automatizado.

| camada | typeName | feições (numberMatched) | metadado |
|---|---|---|---|
| distritos | `geoportal:distrito_municipal` | 96 | 51f75eab-6d90-451e-9f80-c21c1ac72630 |
| subprefeituras | `geoportal:subprefeitura` | 32 | 289e684e-b2be-453d-8d2d-68ec629cd3dc |
| logradouros | `geoportal:segmento_logradouro` | 218294 | 620ed7e9-c4f7-4111-a268-346514a2b135 |
| zoneamento | `geoportal:perimetro_zona_lei_18177_24` | 61784 | afc0cff0-933f-4bd1-8269-cf4ac3762571 |
| escolas | `geoportal:equipamento_educacao_rede_publica` | 1597 | c6ec4473-7c4b-4f97-8bbf-787c3f7b7055 |
| UBS | `geoportal:equipamento_saude_ubs_posto_centro` | 483 | bc44ee6c-e973-4670-b912-9ac8d64b9f56 |
| parques | `geoportal:GEOSAMPA_cadparcs_parque_unidade_conservacao` | 376 | 48f702b4-f2ea-42f4-bacd-5682ae1731e2 |
| hidrografia | `geoportal:drenagem` | 28366 | a3a68cba-d571-4667-8d56-024c1197a069 |

Observações:
- O `resultType=hits` do WFS 2.0 informa 10200 feições para os logradouros, mas o GetFeature devolve
  `numberMatched` de 218294. Em outubro eu tinha anotado 10200 e achado pouco; o número certo é o segundo.
- Páginas de 5000 logradouros chegavam cortadas; com páginas de 2000 o download completa.
- Zoneamento: existe também `perimetro_zona_lei_18081_24`. Usei a da Lei 18.177/2024, que o próprio WFS
  descreve como a LPUOS vigente. O metadado da 18.081 traz um aviso sobre uma ADI que restabelece um artigo
  dela, por isso vale confirmar com a SMUL se o mapa muda.
- Hidrografia: escolhi `drenagem` (rios e córregos, abertos e canalizados) em vez de `massa_d_agua`
  (represas e lagos), porque é a que representa a rede hídrica.
- Parques: o cadastro da SVMA inclui o Cemucam, parque administrado pela Prefeitura mas que fica em Cotia.
  Ele não encosta no município e é descartado no filtro espacial (375 de 376 parques publicados).
- O servidor bloqueia rajadas de requisições ("Requisição Bloqueada"). O coletor espera 2 s entre páginas.

Licença: a página "Informações da Cidade" da SMUL diz que os dados podem ser usados para fins pessoais e
comerciais e redistribuídos, desde que o crédito seja dado ao autor original, a Geoinfo/SMUL. Os campos de
licença dos metadados no GeoNetwork estão vazios. Atribuição usada: "Fonte: Prefeitura do Município de
São Paulo / SMUL, GeoSampa".

## IBGE

- Malha municipal 2024 de SP: `.../malhas_municipais/municipio_2024/UFs/SP/SP_Municipios_2024.zip`
  (645 municípios, EPSG:4674). Filtrando `CD_MUN = 3550308` sobra 1 polígono de 1521 km².
- Setores censitários 2022 de SP: `.../censo_2022/setores/shp/UF/SP_setores_CD2022.zip` (80 MB,
  103319 setores do estado, EPSG:4674). O atributo do município é `CD_MUN`; São Paulo tem 27301 setores.
  O GeoSampa republica a mesma malha (`setor_censitario_2022`, 27301 feições); usei só a do IBGE, que é o
  produtor, para não contar a mesma base duas vezes.

Licença: não achei um termo próprio das malhas. Os termos de uso das bases cartográficas do IBGE (por exemplo
o da BC250) pedem crédito ao IBGE nos trabalhos derivados, e é assim que o catálogo registra.

## SPTrans

O GTFS estático baixa direto de
`https://www.sptrans.com.br/umbraco/Surface/PerfilDesenvolvedor/BaixarGTFS?memberName=sptrans`
(14 MB, sem cadastro). A página `sptrans.com.br/desenvolvedores` responde 403 a acesso automatizado, então
os termos de uso não puderam ser lidos.

O feed traz `stops.txt` (22263 paradas), `shapes.txt` (2268 trajetos), `trips.txt` e `routes.txt`, com linhas
de ônibus (route_type 3), metrô (1) e trem (2). Tem pontos em municípios vizinhos, por isso a camada é
tratada como de cobertura ampla e recortada.

Como reserva, a camada aponta para a cópia do mesmo feed mantida pela Mobility Database
(`https://files.mobilitydatabase.org/mdb-8/latest.zip`). O coletor só usa o espelho se a URL oficial falhar,
e anota no catálogo quando isso acontece.

## Limite municipal e tolerância

O IBGE e a Prefeitura não desenham a divisa do município igual. Comparando a união dos distritos do GeoSampa
com o limite do IBGE: 4,17 km² do território da Prefeitura ficam fora do limite do IBGE e 2,69 km² do IBGE
ficam fora do da Prefeitura. A maior distância de um distrito para fora do limite do IBGE é de 402 m, em
Marsilac.

Por isso as camadas da Prefeitura são filtradas, não recortadas, com tolerância de 500 m: o que cabe nessa
faixa fica como a Prefeitura publicou. Linha ou polígono que passa disso (há trechos de drenagem que chegam a 65 km
para fora) é cortado no limite do IBGE, e o que está inteiro fora é descartado.

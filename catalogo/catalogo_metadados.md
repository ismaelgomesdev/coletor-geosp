# Catálogo de metadados das camadas

## Distritos municipais (`distritos`)

- Descrição: Os 96 distritos do município, criados pela Lei nº 11.220/1992.
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL / Coordenadoria de Produção e Análise de Informação (Geoinfo)
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/51f75eab-6d90-451e-9f80-c21c1ac72630
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:distrito_municipal
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 16/11/2026
- Periodicidade: quando necessário
- Data da coleta: 2026-11-22T18:03:30+00:00
- Última modificação no órgão: 2026-11-16
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 96
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (0 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_distrito_municipal']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | distrito_municipal.8583394 |
| cd_identificador_distrito | int32 | 0 | 8583394 |
| cd_identificador_subprefeitura | int32 | 0 | 4 |
| cd_distrito_municipal | str | 0 | 51 |
| nm_distrito_municipal | str | 0 | MANDAQUI |
| sg_distrito_municipal | str | 0 | MAN |
| tx_escala | str | 0 | 1:5000 |
| sg_fonte_original | str | 0 | GEOGSG |
| dt_criacao | datetime64[ms] | 0 | 2023-11-30 00:00:00 |
| dt_atualizacao | datetime64[ms, UTC] | 0 | 2026-11-16 21:21:03.165000+00:00 |
| cd_usuario_atualizacao | object | 96 |  |
| cd_tipo_discrepancia | int32 | 0 | 199299399 |
| qt_area_quilometro | float64 | 0 | 13.248 |
| qt_area_metro | float64 | 0 | 13248051.57 |
| cd_regiao_05 | int32 | 0 | 3 |
| nm_regiao_05 | str | 0 | Norte |
| cd_regiao_08 | int32 | 0 | 5 |
| nm_regiao_08 | str | 0 | Norte 1 |

## Escolas públicas de ensino fundamental e médio (`escolas`)

- Descrição: Unidades da rede pública de ensino fundamental e médio (municipais e estaduais).
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL / Coordenadoria de Produção e Análise de Informação (Geoinfo)
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/c6ec4473-7c4b-4f97-8bbf-787c3f7b7055
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:equipamento_educacao_rede_publica
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 24/06/2025
- Periodicidade: anual
- Data da coleta: 2026-11-22T18:22:36+00:00
- Última modificação no órgão: a fonte não informa
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 1597
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (0 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | equipamento_educacao_rede_publica.50001 |
| cd_identificador | int32 | 0 | 50001 |
| cd_identificador_tema_equipamento | int32 | 0 | 4 |
| nm_tema_equipamento | str | 0 | EDUCACAO |
| cd_identificador_rede_equipamento | int32 | 0 | 0 |
| nm_rede_equipamento | str | 0 | SEM REDE |
| tx_rede_equipamento | str | 0 | Sem descrição |
| cd_identificador_tipo_equipamento | int32 | 0 | 108 |
| nm_tipo_equipamento | str | 0 | EE |
| tx_tipo_equipamento | str | 0 | EE |
| cd_identificador_classe_equipamento | int32 | 0 | 2 |
| nm_classe_equipamento | str | 0 | REDE PUBLICA ENSINO FUNDAMENTAL/MEDIO |
| tx_classe_equipamento | str | 0 | REDE PUBLICA ENSINO FUNDAMENTAL/MEDIO |
| cd_identificador_esfera_administrativa_equipamento | int32 | 0 | 1 |
| nm_esfera_administrativa_equipamento | str | 0 | ESTADUAL-SE |
| tx_esfera_administrativa_equipamento | str | 0 | REDE ESTADUAL VINCULADA A SECRETARIA DE  |
| cd_equipamento | str | 0 | 35000012 |
| nm_equipamento | str | 0 | AYRES DE MOURA PROFESSOR |
| tx_endereco_equipamento | str | 0 | ARTUR ORLANDO, 907 |
| nm_bairro_equipamento | str | 0 | VILA JAGUARA |
| cd_cep_equipamento | str | 0 | 05118-000 |
| tx_horario_funcionamento | str | 0 |  |
| tx_numero_telefone | str | 18 | 36251934 |
| cd_equipamento_base_origem | str | 0 | 35000012 |

## Hidrografia: rede de drenagem (`hidrografia`)

- Descrição: Rios e córregos da cidade, abertos ou canalizados, da rede de drenagem do GeoSampa (vetores do MDC, do Plano Diretor de Drenagem e canalizações posteriores a 2004).
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL/Geoinfo e Secretaria Municipal de Infraestrutura Urbana e Obras com a FCTH
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/a3a68cba-d571-4667-8d56-024c1197a069
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:drenagem
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 19/08/2026
- Periodicidade: quando necessário
- Data da coleta: 2026-11-22T18:25:49+00:00
- Última modificação no órgão: 2026-08-19
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 28211
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (39 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | drenagem.1 |
| cd_identificador | int32 | 0 | 1 |
| cd_tipo_acidente | str | 0 | ND |
| tx_tipo_acidente | str | 0 |   |
| cd_numero_ordem | str | 0 | 1 |
| nm_acidente | str | 22386 | RIBEIRAO LAJEADO |
| qt_comprimento_hidrografia | float64 | 0 | 63.16628158683 |
| cd_tipo_curso_hidrografia | int32 | 0 | 11 |
| nm_tipo_curso_hidrografia | str | 0 | Trecho em estado natural |
| nm_via_proximo | str | 9766 | R SERESTA DO AMOR |
| nm_descritivo | str | 22393 | Ribeirão Lajeado |
| nm_tipo_trecho | str | 0 | Trecho a céu aberto |
| dt_atualizacao | datetime64[ms, UTC] | 0 | 2026-08-19 03:00:00+00:00 |
| cd_usuario_atualizacao | object | 28211 |  |

## Limite municipal de São Paulo (`limite_municipal`)

- Descrição: Limite do município de São Paulo (código IBGE 3550308), extraído da malha municipal de SP.
- Órgão produtor: Instituto Brasileiro de Geografia e Estatística (IBGE)
- Origem: https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais/15774-malhas.html
- Metadados: não informado
- Download: https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2024/UFs/SP/SP_Municipios_2024.zip
- Licença: Dado público de uso livre com citação obrigatória do IBGE como fonte, regra que aparece nos termos de uso das bases cartográficas do IBGE. Não encontrei um termo próprio para as malhas. (https://geoftp.ibge.gov.br/cartas_e_mapas/bases_cartograficas_continuas/bc250/versao2019/informacoes_tecnicas/BC250_termo_uso_2019.pdf)
- Atribuição: Fonte: IBGE
- Data de referência: 2024
- Periodicidade: anual
- Data da coleta: 2026-11-22T18:02:13+00:00
- Última modificação no órgão: Tue, 29 Apr 2025 13:01:20 GMT
- CRS: EPSG:4674 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: Shapefile (ZIP)
- Registros: 1
- Situação da fonte: testado

Regras de transformação:

1. Filtro por atributo CD_MUN = 3550308
2. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
3. Reprojeção de EPSG:4674 para EPSG:31983
4. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
5. Duplicidades removidas (geometria + atributos idênticos)

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| cd_mun | str | 0 | 3550308 |
| nm_mun | str | 0 | São Paulo |
| cd_rgi | str | 0 | 350001 |
| nm_rgi | str | 0 | São Paulo |
| cd_rgint | str | 0 | 3501 |
| nm_rgint | str | 0 | São Paulo |
| cd_uf | str | 0 | 35 |
| nm_uf | str | 0 | São Paulo |
| sigla_uf | str | 0 | SP |
| cd_regia | str | 0 | 3 |
| nm_regia | str | 0 | Sudeste |
| sigla_rg | str | 0 | SE |
| cd_concu | str | 0 | 3550308 |
| nm_concu | str | 0 | São Paulo/SP |
| area_km2 | float64 | 0 | 1521.202 |

## Logradouros (`logradouros`)

- Descrição: Segmentos de logradouro (eixo e denominação) da base do GeoSampa, composta a partir das bases MDC, Sabesp, SPTrans e SF.
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL / Coordenadoria de Produção e Análise de Informação (Geoinfo)
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/620ed7e9-c4f7-4111-a268-346514a2b135
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:segmento_logradouro
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 29/10/2026
- Periodicidade: quando necessário
- Data da coleta: 2026-11-22T19:03:00+00:00
- Última modificação no órgão: a fonte não informa
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 218279
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS já em EPSG:31983, o CRS nativo da camada, sem reprojeção
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (6 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | segmento_logradouro.1 |
| cd_identificador | int32 | 0 | 1 |
| cd_identificador_logradouro | int32 | 0 | 94504 |
| codlog | str | 26899 | 760021 |
| cd_tipo_logradouro | str | 0 | R |
| cd_titulo_logradouro | str | 182048 | STA |
| tx_preposicao_logradouro | str | 204283 | DAS |
| nm_logradouro | str | 0 | SERRA DO GRAO MOGOL |
| cd_origem_denominacao | object | 218279 |  |
| cd_numero_inicial_par | float64 | 24659 | 604.0 |
| cd_numero_final_par | float64 | 24659 | 676.0 |
| cd_numero_inicial_impar | float64 | 24474 | 605.0 |
| cd_numero_final_impar | float64 | 24474 | 677.0 |
| cd_numero_ordem_segmento | float64 | 15957 | 2.0 |
| qt_leito_carrocavel | int32 | 0 | 1 |

## Paradas de ônibus (GTFS SPTrans) (`paradas_onibus`)

- Descrição: Paradas do GTFS estático da SPTrans (stops.txt) dentro do município.
- Órgão produtor: São Paulo Transporte S.A. (SPTrans)
- Origem: https://www.sptrans.com.br/desenvolvedores/
- Metadados: não informado
- Download: https://www.sptrans.com.br/umbraco/Surface/PerfilDesenvolvedor/BaixarGTFS?memberName=sptrans
- Licença: Arquivo distribuído publicamente pela SPTrans na área de desenvolvedores, sem cadastro para o download. O texto dos termos de uso não pôde ser lido (a página responde 403 a acesso automatizado).
- Atribuição: Fonte: SPTrans
- Data de referência: versão do feed baixada na coleta
- Periodicidade: sem calendário fixo (o feed é republicado quando a rede muda)
- Data da coleta: 2026-11-22T19:03:12+00:00
- Última modificação no órgão: 2026-11-22
- CRS: EPSG:4326 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: GTFS (ZIP com CSV)
- Registros: 22133
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Reprojeção de EPSG:4326 para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Recorte pelo limite municipal: o que está fora é descartado e linhas e polígonos são cortados
5. Duplicidades removidas pela chave ['stop_id']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| stop_id | str | 0 | 18848 |
| stop_name | str | 0 | Clínicas |
| stop_desc | str | 1433 | Ref.: R Paulina / R Maria Afonso |

## Parques e unidades de conservação (`parques`)

- Descrição: Parques municipais e estaduais e unidades de conservação do cadastro de parques (CADPARCS) da SVMA.
- Órgão produtor: Prefeitura do Município de São Paulo, Secretaria Municipal do Verde e do Meio Ambiente (SVMA) / Divisão de Patrimônio Ambiental; distribuição pela Geoinfo/SMUL
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/48f702b4-f2ea-42f4-bacd-5682ae1731e2
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:GEOSAMPA_cadparcs_parque_unidade_conservacao
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: criação do metadado em 01/03/2024
- Periodicidade: não planejada
- Data da coleta: 2026-11-22T18:22:57+00:00
- Última modificação no órgão: a fonte não informa
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 375
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (0 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador_cadparcs_parque_unidade_conservacao']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | cadparcs_parque_unidade_conservacao.356 |
| cd_identificador_cadparcs_parque_unidade_conservacao | int32 | 0 | 356 |
| nm_area | str | 0 | Novo Pinheiros - Bruno Covas |
| tx_tipo_categoria | str | 0 | Parque Linear |
| tx_data_inauguracao | str | 0 | 2022 |
| tx_instrumento_legal_criacao | str | 190 | Res. SMA 74/14 |
| tx_situacao | str | 0 | Parque - Estado |
| nm_administrador | str | 144 | SEMIL/CPP |
| qt_area_metro | float64 | 0 | 1369265.9 |
| cd_pde_2022 | str | 40 | PQ_BT_16 |

## Setores censitários 2022 (`setores_censitarios`)

- Descrição: Setores censitários do Censo 2022 no município de São Paulo, da malha de setores de SP do IBGE.
- Órgão produtor: Instituto Brasileiro de Geografia e Estatística (IBGE)
- Origem: https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais/26565-malhas-de-setores-censitarios-divisoes-intramunicipais.html
- Metadados: não informado
- Download: https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_de_setores_censitarios__divisoes_intramunicipais/censo_2022/setores/shp/UF/SP_setores_CD2022.zip
- Licença: Dado público de uso livre com citação obrigatória do IBGE como fonte, regra que aparece nos termos de uso das bases cartográficas do IBGE. Não encontrei um termo próprio para as malhas. (https://geoftp.ibge.gov.br/cartas_e_mapas/bases_cartograficas_continuas/bc250/versao2019/informacoes_tecnicas/BC250_termo_uso_2019.pdf)
- Atribuição: Fonte: IBGE
- Data de referência: Censo 2022 (malha publicada em 11/11/2024)
- Periodicidade: a cada censo
- Data da coleta: 2026-11-22T18:03:10+00:00
- Última modificação no órgão: Tue, 12 Nov 2024 20:07:59 GMT
- CRS: EPSG:4674 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: Shapefile (ZIP)
- Registros: 27301
- Situação da fonte: testado

Regras de transformação:

1. Filtro por atributo CD_MUN = 3550308
2. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
3. Reprojeção de EPSG:4674 para EPSG:31983
4. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
5. Recorte pelo limite municipal: o que está fora é descartado e linhas e polígonos são cortados
6. Duplicidades removidas pela chave ['cd_setor']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| cd_setor | str | 0 | 355030801000001 |
| situacao | str | 10 | Urbana |
| cd_sit | str | 0 | 1 |
| cd_tipo | str | 0 | 0 |
| area_km2 | float64 | 0 | 0.071796656366711 |
| cd_regiao | str | 0 | 3 |
| nm_regiao | str | 0 | Sudeste |
| cd_uf | str | 0 | 35 |
| nm_uf | str | 0 | São Paulo |
| cd_mun | str | 0 | 3550308 |
| nm_mun | str | 0 | São Paulo |
| cd_dist | str | 0 | 355030801 |
| nm_dist | str | 0 | Água Rasa |
| cd_subdist | str | 0 | 35503080100 |
| nm_subdist | object | 27301 |  |
| cd_bairro | object | 27301 |  |
| nm_bairro | object | 27301 |  |
| cd_nu | str | 27109 | 3550308004 |
| nm_nu | str | 27109 | Sem Denominação |
| cd_fcu | str | 23426 | 35503081115 |
| nm_fcu | str | 23426 | Favelinha Jardim Jaraguá |
| cd_aglom | str | 27281 | 355030800057 |
| nm_aglom | str | 27281 | Aldeia Indígena Ita Endy |
| cd_rgint | str | 0 | 3501 |
| nm_rgint | str | 0 | São Paulo |
| cd_rgi | str | 0 | 350001 |
| nm_rgi | str | 0 | São Paulo |
| cd_concurb | str | 0 | 3550308 |
| nm_concurb | str | 0 | São Paulo/SP |

## Subprefeituras (`subprefeituras`)

- Descrição: As 32 subprefeituras, criadas pela Lei nº 13.339/2002, com limites que respeitam a divisão distrital.
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL / Coordenadoria de Produção e Análise de Informação (Geoinfo)
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/289e684e-b2be-453d-8d2d-68ec629cd3dc
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:subprefeitura
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 16/11/2026
- Periodicidade: quando necessário
- Data da coleta: 2026-11-22T18:03:45+00:00
- Última modificação no órgão: 2026-11-16
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 32
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (0 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_subprefeitura']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | subprefeitura.1 |
| cd_identificador_subprefeitura | int32 | 0 | 1 |
| cd_subprefeitura | str | 0 | 02 |
| nm_subprefeitura | str | 0 | PIRITUBA-JARAGUA |
| tx_escala | str | 0 | 1:5000 |
| sg_fonte_original | str | 0 | GEOGSG |
| dt_criacao | datetime64[ms] | 0 | 2023-11-30 00:00:00 |
| cd_tipo_discrepancia | int32 | 0 | 100200300 |
| dt_atualizacao | datetime64[ms, UTC] | 0 | 2026-11-16 21:23:08.181000+00:00 |
| cd_usuario_atualizacao | str | 0 |  |
| sg_subprefeitura | str | 0 | PJ |
| qt_area_quilometro | int32 | 0 | 55 |
| qt_area_metro | float64 | 0 | 55019791.68 |
| cd_regiao_05 | int32 | 0 | 3 |
| nm_regiao_05 | str | 0 | Norte |
| cd_regiao_08 | int32 | 0 | 4 |
| nm_regiao_08 | str | 0 | Norte 2 |

## Trajetos das linhas (GTFS SPTrans) (`trajetos_onibus`)

- Descrição: Trajetos do GTFS estático da SPTrans (shapes.txt), com a linha e o sentido de trips.txt e routes.txt, recortados pelo limite municipal.
- Órgão produtor: São Paulo Transporte S.A. (SPTrans)
- Origem: https://www.sptrans.com.br/desenvolvedores/
- Metadados: não informado
- Download: https://www.sptrans.com.br/umbraco/Surface/PerfilDesenvolvedor/BaixarGTFS?memberName=sptrans
- Licença: Arquivo distribuído publicamente pela SPTrans na área de desenvolvedores, sem cadastro para o download. O texto dos termos de uso não pôde ser lido (a página responde 403 a acesso automatizado).
- Atribuição: Fonte: SPTrans
- Data de referência: versão do feed baixada na coleta
- Periodicidade: sem calendário fixo (o feed é republicado quando a rede muda)
- Data da coleta: 2026-11-22T19:03:31+00:00
- Última modificação no órgão: 2026-11-22
- CRS: EPSG:4326 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: GTFS (ZIP com CSV)
- Registros: 2267
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Reprojeção de EPSG:4326 para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Recorte pelo limite municipal: o que está fora é descartado e linhas e polígonos são cortados
5. Duplicidades removidas pela chave ['shape_id']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| shape_id | str | 0 | 17838 |
| route_id | str | 0 | METRÔ L1 |
| trip_headsign | str | 0 | TUCURUVI |
| direction_id | str | 0 | 0 |
| route_short_name | str | 0 | METRÔ L1 |
| route_long_name | str | 0 | TUCURUVI - JABAQUARA |
| route_type | str | 0 | 1 |
| route_color | str | 0 | 0455A1 |

## UBS, postos e centros de saúde (`ubs_unidades_saude`)

- Descrição: Unidades básicas de saúde, postos e centros de saúde da cidade, conforme a camada do GeoSampa.
- Órgão produtor: Prefeitura do Município de São Paulo, Secretaria Municipal da Saúde (SMS) e Secretaria Estadual de Saúde (SES); distribuição pela Geoinfo/SMUL
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/bc44ee6c-e973-4670-b912-9ac8d64b9f56
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:equipamento_saude_ubs_posto_centro
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 19/11/2026
- Periodicidade: anual
- Data da coleta: 2026-11-22T18:22:41+00:00
- Última modificação no órgão: a fonte não informa
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 483
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (0 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | equipamento_saude_ubs_posto_centro.12003 |
| cd_identificador | int32 | 0 | 120032 |
| cd_identificador_tema_equipamento | int32 | 0 | 6 |
| nm_tema_equipamento | str | 0 | SAUDE |
| cd_identificador_rede_equipamento | int32 | 0 | 0 |
| nm_rede_equipamento | str | 0 | SEM REDE |
| tx_rede_equipamento | str | 0 | Sem descrição |
| cd_identificador_tipo_equipamento | int32 | 0 | 45 |
| nm_tipo_equipamento | str | 0 | Unidade Básica de Saúde |
| tx_tipo_equipamento | str | 0 | Atendimento básico em Pediatria, Ginecol |
| cd_identificador_classe_equipamento | int32 | 0 | 5 |
| nm_classe_equipamento | str | 0 | UBS/POSTO DE SAÚDE/CENTRO DE SAÚDE |
| tx_classe_equipamento | str | 0 | O PRIMEIRO CONTATO DO PACIENTE COM O SUS |
| cd_identificador_esfera_administrativa_equipamento | int32 | 0 | 1 |
| nm_esfera_administrativa_equipamento | str | 0 | Municipal |
| tx_esfera_administrativa_equipamento | str | 0 | Administração municipal |
| cd_equipamento | str | 0 | 895 |
| nm_equipamento | str | 0 | AMA/UBS ÁGUA RASA - DR. MARCOS ANDRADE C |
| tx_endereco_equipamento | str | 0 | R. SERRA DE JAIRE, 1480 |
| nm_bairro_equipamento | str | 0 | ÁGUA RASA |
| cd_cep_equipamento | str | 0 | 03175-001 |
| tx_horario_funcionamento | object | 483 |  |
| tx_numero_telefone | object | 483 |  |
| cd_equipamento_base_origem | object | 483 |  |

## Zoneamento (Lei 18.177/2024, mapa 1) (`zoneamento`)

- Descrição: Perímetros das zonas do Mapa 1 da Lei nº 18.177/2024, Lei de Parcelamento, Uso e Ocupação do Solo (LPUOS) vigente.
- Órgão produtor: Prefeitura do Município de São Paulo, SMUL / Coordenadoria de Legislação de Uso e Ocupação do Solo (DEUSO); distribuição pela Geoinfo/SMUL
- Origem: https://geosampa.prefeitura.sp.gov.br
- Metadados: https://metadados.geosampa.prefeitura.sp.gov.br/geonetwork/srv/api/records/afc0cff0-933f-4bd1-8269-cf4ac3762571
- Download: http://wfs.geosampa.prefeitura.sp.gov.br/geoserver/geoportal/wfs?typeName=geoportal:perimetro_zona_lei_18177_24
- Licença: Uso livre, pessoal ou comercial, e redistribuição permitida com crédito ao autor original (Geoinfo/SMUL), conforme a página Informações da Cidade da SMUL. Os campos de licença dos metadados no GeoNetwork estão vazios. (https://prefeitura.sp.gov.br/licenciamento/desenvolvimento_urbano/dados_estatisticos/info_cidade/)
- Atribuição: Fonte: Prefeitura do Município de São Paulo / SMUL, GeoSampa
- Data de referência: revisão do metadado em 28/03/2025
- Periodicidade: sem previsão (muda com a lei)
- Data da coleta: 2026-11-22T18:22:23+00:00
- Última modificação no órgão: 2025-03-28
- CRS: EPSG:31983 (original), EPSG:31983 (final)
- Cobertura: Município de São Paulo (IBGE 3550308)
- Formato: WFS (GeoJSON)
- Registros: 61775
- Situação da fonte: testado

Regras de transformação:

1. Nomes de atributos em snake_case sem acento; geometria na coluna 'geom'
2. Pedido ao WFS em EPSG:4326 e reprojetado para EPSG:31983
3. Geometrias nulas e vazias removidas, inválidas reparadas com make_valid, convertidas para 2D e Multi*
4. Filtro espacial pelo limite municipal com tolerância de 500 m; o que cabe na faixa não é alterado e linhas e polígonos que passam dela são cortados no limite (10 cortados nesta coleta)
5. Duplicidades removidas pela chave ['cd_identificador']

Dicionário de atributos:

| atributo | tipo | nulos | exemplo |
|---|---|---|---|
| id | str | 0 | perimetro_zona_lei_18177_24.500001 |
| cd_identificador | int32 | 0 | 500001 |
| tx_zoneamento_perimetro | str | 10714 | Clubes Esportivos Sociais |
| tx_observacao_perimetro | str | 61714 | Item 16 das razões de veto |
| cd_zoneamento_perimetro | str | 0 | AC-1 |
| cd_tipo_legislacao_zoneamento | str | 0 | L |
| cd_numero_legislacao_zoneamento | int32 | 0 | 18177 |
| an_legislacao_zoneamento | int32 | 0 | 2024 |
| dt_atualizacao | datetime64[ms, UTC] | 0 | 2025-03-28 03:00:00+00:00 |
| cd_usuario_atualizacao | object | 61775 |  |

#!/bin/sh
# Cria o usuário só de leitura que o GeoServer usa para ler o schema sp.
# Roda uma vez, na criação do banco pelo docker compose. A senha vem do .env.
set -e
if [ -z "$GEOSERVER_PG_PASSWORD" ]; then
  echo "GEOSERVER_PG_PASSWORD vazio, usuário somente leitura não criado"
  exit 0
fi
psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
  -v banco="$POSTGRES_DB" -v usuario="${GEOSERVER_PG_USER:-geoserver_ro}" -v senha="$GEOSERVER_PG_PASSWORD" <<'SQL'
CREATE ROLE :"usuario" LOGIN PASSWORD :'senha';
GRANT CONNECT ON DATABASE :"banco" TO :"usuario";
GRANT USAGE ON SCHEMA sp TO :"usuario";
ALTER DEFAULT PRIVILEGES IN SCHEMA sp GRANT SELECT ON TABLES TO :"usuario";
SQL

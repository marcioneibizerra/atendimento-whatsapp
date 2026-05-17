#!/bin/sh
echo "Aguardando WAHA iniciar..."

sleep 15

echo "Criando sessão default..."

curl -X POST http://waha:3000/api/sessions/start \
  -H "Content-Type: application/json" \
  -H "X-Api-Key: ${WAHA_API_KEY}" \
  -d '{
    "name": "default"
}'
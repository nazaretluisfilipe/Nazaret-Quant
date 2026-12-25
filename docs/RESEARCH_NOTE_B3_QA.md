# Research Note: B3 C1 Deterministic Validation

- **Objetivo:** Registrar o rigor de ingestão offline para COTAHIST sem suposições de rentabilidade.
- **Tratamento de dados:** Verificação de comprimento fixo (>=245 bytes), codificação latin-1, consistência OHLC estrita e rejeição de registros duplicados por chave (data + símbolo + mercado).
- **Limitações:** Sem ajuste de proventos, sem dados intradiários e sem autorização de P&L.

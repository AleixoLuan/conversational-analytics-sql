-- 1. Taxa de retenção no Bot e média de satisfação (CSAT) por canal de atendimento
SELECT 
    canal,
    COUNT(*) AS total_tickets,
    ROUND(AVG(CASE WHEN resolvido_por_bot = 1 THEN 100.0 ELSE 0.0 END), 1) AS taxa_resolucao_bot_pct,
    ROUND(AVG(nota_csat), 2) AS media_csat
FROM tickets
GROUP BY canal
ORDER BY total_tickets DESC;

-- 2. Clientes Enterprise com tickets transferidos para humanos (usando CTE + JOIN)
WITH TicketsHumanos AS (
    SELECT 
        cliente_id, 
        COUNT(*) AS qtd_transbordo, 
        ROUND(AVG(tempo_resposta_seg), 1) AS tempo_medio_seg
    FROM tickets
    WHERE resolvido_por_bot = 0
    GROUP BY cliente_id
)
SELECT 
    c.nome AS cliente, 
    c.plano, 
    t.qtd_transbordo, 
    t.tempo_medio_seg
FROM clientes c
JOIN TicketsHumanos t ON c.id = t.cliente_id
WHERE c.plano = 'Enterprise';

-- 3. Comparativo geral de velocidade e satisfação: Atendimento Bot vs. Humano
SELECT 
    CASE WHEN resolvido_por_bot = 1 THEN 'Bot IA' ELSE 'Atendente Humano' END AS tipo_atendimento,
    COUNT(*) AS total_atendimentos,
    ROUND(AVG(tempo_resposta_seg), 1) AS tempo_medio_resposta_seg,
    ROUND(AVG(nota_csat), 2) AS media_csat
FROM tickets
GROUP BY resolvido_por_bot;
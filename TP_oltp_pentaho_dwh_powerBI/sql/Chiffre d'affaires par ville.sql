SELECT
    c.ville,
    SUM(f.montant_total) AS chiffre_affaires,
    COUNT(DISTINCT f.id_client_dim) AS nombre_clients,
    COUNT(*) AS nombre_ventes
FROM FactVentes f
INNER JOIN DimClient c
    ON f.id_client_dim = c.id_client_dim
GROUP BY c.ville
ORDER BY chiffre_affaires DESC;

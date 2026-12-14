USE ventes_oltp;

-- Compter les lignes de chaque table
SELECT 'clients' AS table_name, COUNT(*) AS nb_lignes FROM clients
UNION ALL
SELECT 'produits', COUNT(*) FROM produits
UNION ALL
SELECT 'commandes', COUNT(*) FROM commandes
UNION ALL
SELECT 'lignes_commandes', COUNT(*) FROM lignes_commandes;

-- Afficher quelques exemples
SELECT * FROM clients LIMIT 5;
SELECT * FROM produits LIMIT 5;
SELECT * FROM commandes LIMIT 5;
SELECT * FROM lignes_commandes LIMIT 5;
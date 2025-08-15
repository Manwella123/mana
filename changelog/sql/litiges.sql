CREATE TABLE IF NOT EXISTS target2.litiges (
    "Code_Dispute" VARCHAR(255),
    "Description" VARCHAR(255),
    "Classification" VARCHAR(255),
    "Canal" VARCHAR(255),
    "Origine" VARCHAR(255),
    "id" INTEGER PRIMARY KEY
);
INSERT INTO target2.litiges ("Code_Dispute", "Description", "Classification", "Canal", "Origine", "id") VALUES
('531', 'DISPUTE-COLLAB DECLINED - TIER 1', 'Litiges', 'Commun', 'Domestique', 1), 
('556', 'DISPUTE-COLLAB EXPIRED (AUTO-ACCEPT)', 'Litiges', 'Commun', 'Domestique', 2), 
('686', 'DISPUTE-COLLAB PRE-ARB EXPIRED (AUTO-ACCEPT)', 'Litiges', 'Commun', 'Domestique', 3), 
('181', 'DISPUTE-ALLOC PRE-ARB ACCEPTED - TIER 1', 'Litiges', 'Commun', 'Domestique', 4), 
('186', 'DISPUTE-ALLOC PRE-ARB EXPIRED (AUTO-ACCEPT)', 'Litiges', 'Commun', 'Domestique', 5), 
('161', 'DISPUTE-ALLOC PRE-ARB DECLINED - TIER 1', 'Litiges', 'Commun', 'Domestique', 6), 
('107', 'DISPUTES BLOCKED AT SUBMISSION', 'Litiges', 'Commun', 'Domestique', 7), 
('120', 'DISPUTES SUBMITTED TO ALLOCATION', 'Litiges', 'Commun', 'Domestique', 8), 
('520', 'DISPUTE SUBMITTED TO COLLABORATION', 'Litiges', 'Commun', 'Domestique', 9);


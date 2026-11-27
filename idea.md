Problem: Library patrons with active holds cannot reliably track expiration windows across multiple library systems. Example: A patron places 3 holds across different library branches but forgets the pickup deadline for one, causing the book to return to the shelf and their place in line to be forfeited, requiring re-request and restarting the wait.

Who: Public library patrons who have placed holds on books and need to track pickup deadlines, due dates, and loan status. Particularly those managing holds for family members or across 2+ library systems.

Today: Patrons cope by manually checking library portals (infrequent, internet-dependent), writing due dates in planners (easily lost), or relying on delayed email/SMS notifications from libraries. This hurts because missed hold windows mean wasted reserves, re-request delays, and lost placement in queues.

Alternatives: 
1. Library online portal - requires internet, no local data persistence, no CSV export, consolidated view only within one system
2. Spreadsheet (Excel/Google Sheets) - manual entry burden, privacy concerns with cloud sync, not library-specific, no automated date logic

Why this wins: Purpose-built Python CLI with local JSON storage (works offline), automatic due date calculations, hold expiration alerts, and CSV export for personal records. Designed specifically for library patron workflows, not general-purpose tracking.

VERDICT: BUILD
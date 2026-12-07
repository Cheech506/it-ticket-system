REVOKE CREATE ON SCHEMA public FROM PUBLIC;
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM PUBLIC;

GRANT USAGE ON SCHEMA public TO ticket_employee;

GRANT SELECT (id, username, full_name)
ON users TO ticket_employee;

GRANT SELECT ON tickets TO ticket_employee;

GRANT INSERT (title, description, created_by)
ON tickets TO ticket_employee;

GRANT USAGE ON SEQUENCE tickets_id_seq TO ticket_employee;



-- Technicians can look up users and tickets.
GRANT USAGE ON SCHEMA public TO ticket_technician;

GRANT SELECT (id, username, full_name)
ON users TO ticket_technician;

GRANT SELECT ON tickets TO ticket_technician;

-- Technicians can read and add internal notes.
GRANT SELECT ON ticket_notes TO ticket_technician;

GRANT INSERT (ticket_id, author_id, note_text)
ON ticket_notes TO ticket_technician;

GRANT USAGE ON SEQUENCE ticket_notes_id_seq
TO ticket_technician;

-- Managers can review all three tables.
GRANT USAGE ON SCHEMA public TO ticket_manager;

GRANT SELECT ON users, tickets, ticket_notes
TO ticket_manager;
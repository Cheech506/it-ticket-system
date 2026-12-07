INSERT INTO users (username, full_name, email, role)
VALUES
    ('alex', 'Alex Morgan', 'alex@example.com', 'employee'),
    ('sam', 'Sam Taylor', 'sam@example.com', 'technician'),
    ('jordan', 'Jordan Lee', 'jordan@example.com', 'manager');

INSERT INTO tickets (title, description, created_by, assigned_to)
VALUES (
    'Printer will not connect',
    'The office printer is unavailable from my computer.',
    (SELECT id FROM users WHERE username = 'alex'),
    (SELECT id FROM users WHERE username = 'sam')
);

INSERT INTO ticket_notes (ticket_id, author_id, note_text)
VALUES (
    (SELECT id FROM tickets WHERE title = 'Printer will not connect'),
    (SELECT id FROM users WHERE username = 'sam'),
    'Initial checks suggest an incorrect printer network setting.'
);
-- Связь "многие-ко-многим": заявка может касаться нескольких ПК
CREATE TABLE ticket_workstations (
    ticket_id INTEGER NOT NULL REFERENCES tickets(id) ON DELETE CASCADE,
    workstation_id INTEGER NOT NULL REFERENCES workstations(id) ON DELETE CASCADE,
    PRIMARY KEY (ticket_id, workstation_id)
);

CREATE INDEX idx_ticket_workstations_ticket_id ON ticket_workstations(ticket_id);
CREATE INDEX idx_ticket_workstations_workstation_id ON ticket_workstations(workstation_id);
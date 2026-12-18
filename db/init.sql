-- Causeway Database Schema
-- Automatically executed on first PostgreSQL container start

-- Clients table: stores client/org profiles
CREATE TABLE IF NOT EXISTS clients (
    client_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    output_style_template VARCHAR(50) DEFAULT 'markdown',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Sessions table: active requirements-gathering workspaces
CREATE TABLE IF NOT EXISTS sessions (
    session_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    client_id UUID NOT NULL REFERENCES clients(client_id) ON DELETE CASCADE,
    title VARCHAR(500),
    status VARCHAR(50) DEFAULT 'active',
    phase VARCHAR(50) DEFAULT 'ingestion',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- State history table: LangGraph execution snapshots for session resume
CREATE TABLE IF NOT EXISTS state_history (
    id SERIAL PRIMARY KEY,
    session_id UUID NOT NULL REFERENCES sessions(session_id) ON DELETE CASCADE,
    state_snapshot JSONB NOT NULL,
    step_name VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_sessions_client_id ON sessions(client_id);
CREATE INDEX IF NOT EXISTS idx_state_history_session_id ON state_history(session_id);
CREATE INDEX IF NOT EXISTS idx_state_history_created_at ON state_history(created_at);

-- Insert a default client for local development
INSERT INTO clients (name, output_style_template)
VALUES ('Local Dev Client', 'markdown')
ON CONFLICT DO NOTHING;

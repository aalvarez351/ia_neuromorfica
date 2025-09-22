-- Base de datos para IA Neuromórfica Democratizada
-- Optimizada para alta velocidad y datos científicos

-- Crear extensiones útiles
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_stat_statements";

-- Tabla de usuarios/sesiones
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_login TIMESTAMP WITH TIME ZONE,
    preferences JSONB DEFAULT '{}'
);

-- Tabla de experimentos científicos
CREATE TABLE IF NOT EXISTS experiments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL, -- 'mlp', 'snn', 'hybrid'
    parameters JSONB NOT NULL,
    status VARCHAR(20) DEFAULT 'running', -- 'running', 'completed', 'failed'
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    duration INTERVAL,
    results JSONB
);

-- Tabla de métricas de rendimiento (optimizada para velocidad)
CREATE TABLE IF NOT EXISTS metrics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    experiment_id UUID REFERENCES experiments(id),
    metric_name VARCHAR(100) NOT NULL,
    metric_value NUMERIC NOT NULL,
    unit VARCHAR(50),
    recorded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tabla de modelos entrenados (metadatos)
CREATE TABLE IF NOT EXISTS models (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    experiment_id UUID REFERENCES experiments(id),
    name VARCHAR(255) NOT NULL,
    architecture JSONB NOT NULL,
    weights_path TEXT, -- Ruta en Redis/cache
    performance JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tabla de datasets utilizados
CREATE TABLE IF NOT EXISTS datasets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    size INTEGER, -- número de muestras
    features INTEGER, -- número de características
    source VARCHAR(255), -- 'mnist', 'custom', etc.
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tabla de análisis inmobiliario (caso de uso específico)
CREATE TABLE IF NOT EXISTS real_estate_analysis (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    experiment_id UUID REFERENCES experiments(id),
    property_id VARCHAR(50),
    predicted_price NUMERIC,
    actual_price NUMERIC,
    price_difference NUMERIC,
    recommendation VARCHAR(20), -- 'buy', 'sell', 'hold'
    confidence_score NUMERIC,
    analyzed_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Índices para máxima velocidad
CREATE INDEX IF NOT EXISTS idx_experiments_user_id ON experiments(user_id);
CREATE INDEX IF NOT EXISTS idx_experiments_type ON experiments(type);
CREATE INDEX IF NOT EXISTS idx_experiments_status ON experiments(status);
CREATE INDEX IF NOT EXISTS idx_experiments_created_at ON experiments(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_metrics_experiment_id ON metrics(experiment_id);
CREATE INDEX IF NOT EXISTS idx_metrics_name ON metrics(metric_name);
CREATE INDEX IF NOT EXISTS idx_real_estate_analysis_recommendation ON real_estate_analysis(recommendation);

-- Vista para análisis rápido de experimentos
CREATE OR REPLACE VIEW experiment_summary AS
SELECT
    e.id,
    e.name,
    e.type,
    e.status,
    e.created_at,
    e.duration,
    COUNT(m.id) as metrics_count,
    AVG(CASE WHEN m.metric_name = 'accuracy' THEN m.metric_value END) as avg_accuracy,
    MAX(CASE WHEN m.metric_name = 'training_time' THEN m.metric_value END) as training_time
FROM experiments e
LEFT JOIN metrics m ON e.id = m.experiment_id
GROUP BY e.id, e.name, e.type, e.status, e.created_at, e.duration;

-- Insertar datos de ejemplo
INSERT INTO datasets (name, description, size, features, source) VALUES
('MNIST', 'Dataset de dígitos manuscritos', 70000, 784, 'mnist'),
('Panama Real Estate', 'Datos inmobiliarios de Panamá', 159, 12, 'custom')
ON CONFLICT (name) DO NOTHING;

-- Usuario por defecto para demos
INSERT INTO users (email, preferences) VALUES
('demo@neuromorphic.ai', '{"theme": "dark", "language": "es"}')
ON CONFLICT (email) DO NOTHING;
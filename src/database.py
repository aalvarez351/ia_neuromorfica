"""
Módulo de base de datos súper veloz para IA Neuromórfica Democratizada
Integra Redis (cache ultra-rápida) y PostgreSQL (datos estructurados)
Optimizado para operaciones científicas de alto rendimiento
"""

import os
import json
import asyncio
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
import redis.asyncio as redis
import asyncpg
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text
import logging

logger = logging.getLogger(__name__)

class NeuromorphicDatabase:
    """
    Base de datos híbrida súper veloz para IA neuromórfica
    - Redis: Cache ultra-rápido para resultados en tiempo real
    - PostgreSQL: Almacenamiento persistente de datos científicos
    """

    def __init__(self):
        # Configuración Redis (cache ultra-rápida)
        self.redis_host = os.getenv("REDIS_HOST", "redis")
        self.redis_port = int(os.getenv("REDIS_PORT", 6379))
        self.redis_client: Optional[redis.Redis] = None

        # Configuración PostgreSQL (datos estructurados)
        self.pg_host = os.getenv("POSTGRES_HOST", "postgres")
        self.pg_port = int(os.getenv("POSTGRES_PORT", 5432))
        self.pg_user = os.getenv("POSTGRES_USER", "neuromorphic_user")
        self.pg_password = os.getenv("POSTGRES_PASSWORD", "neuromorphic_password_2024")
        self.pg_database = os.getenv("POSTGRES_DB", "neuromorphic_db")

        # Pool de conexiones PostgreSQL
        self.pg_pool: Optional[asyncpg.Pool] = None

        # SQLAlchemy para operaciones complejas
        self.engine = None
        self.async_session = None

    async def connect(self):
        """Establecer conexiones a ambas bases de datos"""
        try:
            # Conectar Redis (cache ultra-rápida)
            self.redis_client = redis.Redis(
                host=self.redis_host,
                port=self.redis_port,
                decode_responses=True,
                socket_connect_timeout=5,
                retry_on_timeout=True
            )

            # Verificar conexión Redis
            await self.redis_client.ping()
            logger.info("✅ Redis conectado - Cache ultra-rápida activada")

            # Conectar PostgreSQL (datos estructurados)
            self.pg_pool = await asyncpg.create_pool(
                host=self.pg_host,
                port=self.pg_port,
                user=self.pg_user,
                password=self.pg_password,
                database=self.pg_database,
                min_size=5,
                max_size=20,
                command_timeout=60
            )

            # Verificar conexión PostgreSQL
            async with self.pg_pool.acquire() as conn:
                result = await conn.fetchval("SELECT version()")
                logger.info(f"✅ PostgreSQL conectado - {result.split()[0]} {result.split()[1]}")

            # Configurar SQLAlchemy
            database_url = f"postgresql+asyncpg://{self.pg_user}:{self.pg_password}@{self.pg_host}:{self.pg_port}/{self.pg_database}"
            self.engine = create_async_engine(database_url, echo=False)
            self.async_session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)

            logger.info("🎉 Base de datos híbrida completamente operativa")

        except Exception as e:
            logger.error(f"❌ Error conectando bases de datos: {e}")
            raise

    async def disconnect(self):
        """Cerrar conexiones de ambas bases de datos"""
        if self.redis_client:
            await self.redis_client.close()
        if self.pg_pool:
            await self.pg_pool.close()
        if self.engine:
            await self.engine.dispose()
        logger.info("🔌 Conexiones de base de datos cerradas")

    # ==================== OPERACIONES REDIS (ULTRA-RÁPIDAS) ====================

    async def cache_experiment_result(self, experiment_id: str, result: Dict[str, Any], ttl_seconds: int = 3600):
        """Cache resultado de experimento en Redis (lecturas ultra-rápidas)"""
        key = f"experiment:{experiment_id}:result"
        await self.redis_client.setex(key, ttl_seconds, json.dumps(result))
        logger.debug(f"📦 Resultado cacheado: {experiment_id}")

    async def get_cached_experiment_result(self, experiment_id: str) -> Optional[Dict[str, Any]]:
        """Obtener resultado cacheado (microsegundos)"""
        key = f"experiment:{experiment_id}:result"
        result = await self.redis_client.get(key)
        return json.loads(result) if result else None

    async def cache_model_weights(self, model_id: str, weights: Dict[str, Any], ttl_seconds: int = 7200):
        """Cache pesos de modelo entrenado"""
        key = f"model:{model_id}:weights"
        await self.redis_client.setex(key, ttl_seconds, json.dumps(weights))

    async def get_model_weights(self, model_id: str) -> Optional[Dict[str, Any]]:
        """Obtener pesos de modelo cacheados"""
        key = f"model:{model_id}:weights"
        weights = await self.redis_client.get(key)
        return json.loads(weights) if weights else None

    async def increment_metric(self, metric_name: str, value: float = 1.0):
        """Incrementar contador de métricas (atómico)"""
        key = f"metrics:{metric_name}"
        await self.redis_client.incrbyfloat(key, value)

    async def get_metric(self, metric_name: str) -> float:
        """Obtener valor de métrica"""
        key = f"metrics:{metric_name}"
        value = await self.redis_client.get(key)
        return float(value) if value else 0.0

    # ==================== OPERACIONES POSTGRESQL (PERSISTENTES) ====================

    async def save_experiment(self, experiment_data: Dict[str, Any]) -> str:
        """Guardar experimento completo en PostgreSQL"""
        async with self.pg_pool.acquire() as conn:
            experiment_id = await conn.fetchval("""
                INSERT INTO experiments (user_id, name, type, parameters, status, results)
                VALUES ($1, $2, $3, $4, $5, $6)
                RETURNING id
            """,
            experiment_data.get('user_id'),
            experiment_data['name'],
            experiment_data['type'],
            json.dumps(experiment_data['parameters']),
            experiment_data.get('status', 'running'),
            json.dumps(experiment_data.get('results', {}))
            )

            # Cachear resultado si está completo
            if experiment_data.get('status') == 'completed':
                await self.cache_experiment_result(str(experiment_id), experiment_data)

            return str(experiment_id)

    async def update_experiment_status(self, experiment_id: str, status: str, results: Dict = None):
        """Actualizar estado de experimento"""
        async with self.pg_pool.acquire() as conn:
            await conn.execute("""
                UPDATE experiments
                SET status = $1, results = $2, completed_at = CASE WHEN $1 = 'completed' THEN NOW() ELSE NULL END,
                    duration = CASE WHEN $1 = 'completed' THEN NOW() - created_at ELSE NULL END
                WHERE id = $3
            """, status, json.dumps(results or {}), experiment_id)

            # Actualizar cache si está completo
            if status == 'completed' and results:
                await self.cache_experiment_result(experiment_id, results)

    async def save_metrics(self, experiment_id: str, metrics: List[Dict[str, Any]]):
        """Guardar métricas de rendimiento en lote"""
        async with self.pg_pool.acquire() as conn:
            await conn.executemany("""
                INSERT INTO metrics (experiment_id, metric_name, metric_value, unit)
                VALUES ($1, $2, $3, $4)
            """, [(experiment_id, m['name'], m['value'], m.get('unit')) for m in metrics])

    async def get_experiment_summary(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Obtener resumen de experimentos recientes (desde cache si posible)"""
        cache_key = f"experiment_summary:{limit}"
        cached = await self.redis_client.get(cache_key)

        if cached:
            return json.loads(cached)

        # Si no está en cache, consultar PostgreSQL
        async with self.pg_pool.acquire() as conn:
            rows = await conn.fetch("""
                SELECT * FROM experiment_summary
                ORDER BY created_at DESC
                LIMIT $1
            """, limit)

            results = [dict(row) for row in rows]

            # Cachear por 5 minutos
            await self.redis_client.setex(cache_key, 300, json.dumps(results))

            return results

    async def save_real_estate_analysis(self, analysis_data: List[Dict[str, Any]]):
        """Guardar análisis inmobiliario en lote (optimizado para velocidad)"""
        async with self.pg_pool.acquire() as conn:
            await conn.executemany("""
                INSERT INTO real_estate_analysis
                (experiment_id, property_id, predicted_price, actual_price,
                 price_difference, recommendation, confidence_score)
                VALUES ($1, $2, $3, $4, $5, $6, $7)
            """, [(
                data['experiment_id'],
                data['property_id'],
                data['predicted_price'],
                data['actual_price'],
                data['price_difference'],
                data['recommendation'],
                data['confidence_score']
            ) for data in analysis_data])

    async def get_top_real_estate_opportunities(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Obtener mejores oportunidades inmobiliarias (desde cache)"""
        cache_key = f"real_estate_top:{limit}"
        cached = await self.redis_client.get(cache_key)

        if cached:
            return json.loads(cached)

        async with self.pg_pool.acquire() as conn:
            rows = await conn.fetch("""
                SELECT * FROM real_estate_analysis
                WHERE recommendation = 'buy'
                ORDER BY confidence_score DESC, price_difference DESC
                LIMIT $1
            """, limit)

            results = [dict(row) for row in rows]

            # Cachear por 10 minutos
            await self.redis_client.setex(cache_key, 600, json.dumps(results))

            return results

    # ==================== UTILIDADES DE RENDIMIENTO ====================

    async def get_database_stats(self) -> Dict[str, Any]:
        """Obtener estadísticas de rendimiento de ambas bases de datos"""
        stats = {
            'redis': {},
            'postgresql': {},
            'cache_hit_rate': 0.0
        }

        # Estadísticas Redis
        if self.redis_client:
            info = await self.redis_client.info()
            stats['redis'] = {
                'connected_clients': info.get('connected_clients', 0),
                'used_memory_human': info.get('used_memory_human', '0B'),
                'total_commands_processed': info.get('total_commands_processed', 0),
                'keyspace_hits': info.get('keyspace_hits', 0),
                'keyspace_misses': info.get('keyspace_misses', 0)
            }

        # Estadísticas PostgreSQL
        if self.pg_pool:
            async with self.pg_pool.acquire() as conn:
                # Número de conexiones activas
                active_connections = await conn.fetchval("""
                    SELECT count(*) FROM pg_stat_activity
                    WHERE datname = current_database()
                """)

                # Tamaño de la base de datos
                db_size = await conn.fetchval("""
                    SELECT pg_size_pretty(pg_database_size(current_database()))
                """)

                stats['postgresql'] = {
                    'active_connections': active_connections,
                    'database_size': db_size
                }

        # Calcular hit rate de cache
        redis_info = stats['redis']
        hits = redis_info.get('keyspace_hits', 0)
        misses = redis_info.get('keyspace_misses', 0)
        total = hits + misses
        stats['cache_hit_rate'] = (hits / total * 100) if total > 0 else 0.0

        return stats

    async def health_check(self) -> Dict[str, Any]:
        """Verificación completa de salud de ambas bases de datos"""
        health = {
            'redis': False,
            'postgresql': False,
            'overall': False
        }

        # Verificar Redis
        try:
            if self.redis_client:
                await self.redis_client.ping()
                health['redis'] = True
        except:
            pass

        # Verificar PostgreSQL
        try:
            if self.pg_pool:
                async with self.pg_pool.acquire() as conn:
                    await conn.fetchval("SELECT 1")
                    health['postgresql'] = True
        except:
            pass

        health['overall'] = health['redis'] and health['postgresql']
        return health

# Instancia global de la base de datos
db = NeuromorphicDatabase()

async def init_database():
    """Inicializar conexiones de base de datos"""
    await db.connect()

async def close_database():
    """Cerrar conexiones de base de datos"""
    await db.disconnect()
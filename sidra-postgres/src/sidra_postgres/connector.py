import psycopg_pool

db_pool: psycopg_pool.AsyncConnectionPool = None

async def init_db_pool():
    """Initialize async PostgreSQL connection pool."""
    global db_pool
    if db_pool is None:
        db_pool = psycopg_pool.AsyncConnectionPool(
            conninfo="dbname=pydatabase user=pyuser password=pypassword host=localhost port=5432",
            min_size=1,
            max_size=10,
            num_workers=3,
            timeout=10, 
            open=False
        )
        await db_pool.open()   # ✅ required in psycopg3 >= 3.2

async def close_db_pool():
    """Close the DB connection pool."""
    global db_pool
    if db_pool:
        await db_pool.close()
        db_pool = None

def get_db_pool():
    if db_pool is None:
        raise RuntimeError("DB pool not initialized. Call init_db_pool() first.")
    return db_pool

# ---------- Helper Functions ----------
async def db_fetch_one(sql: str, params: tuple = None):
    """Fetch a single row."""
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            return await cur.fetchone()

async def db_fetch_all(sql: str, params: tuple = None):
    """Fetch all rows."""
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            return await cur.fetchall()

async def db_execute(sql: str, params: tuple = None):
    """Execute INSERT, UPDATE, DELETE."""
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            return cur.rowcount  # Returns number of affected rows

async def db_execute_returning(sql: str, params: tuple = None):
    """
    Execute INSERT, UPDATE, DELETE with RETURNING and return rows as list of dicts.
    Example: INSERT ... RETURNING id, name
    """
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            if cur.description:  # means RETURNING clause exists
                col_names = [desc.name for desc in cur.description]
                rows = await cur.fetchall()
                return [dict(zip(col_names, row)) for row in rows]
            return None

# ---------- JSON-returning Helper ----------
async def db_fetch_all_json(sql: str, params: tuple = None):
    """Fetch all rows as list of dicts {col: value}."""
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            col_names = [desc.name for desc in cur.description]
            rows = await cur.fetchall()
            return [dict(zip(col_names, row)) for row in rows]

async def db_fetch_one_json(sql: str, params: tuple = None):
    """Fetch a single row as dict {col: value}."""
    async with db_pool.connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(sql, params or ())
            col_names = [desc.name for desc in cur.description]
            row = await cur.fetchone()
            return dict(zip(col_names, row)) if row else None
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL is None:
    raise ValueError("❌ DATABASE_URL not found in .env file. Please set it.")

engine = create_engine(DATABASE_URL)

def load_data(df, table_name="todos"):
    """Load DataFrame to PostgreSQL with upsert logic."""
    try:
        with engine.begin() as conn:
            conn.execute(text("SELECT 1"))
            print("✅ Database connected")
        
        # Create table with lowercase column names
        with engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS todos (
                    userid INTEGER,
                    id INTEGER PRIMARY KEY,
                    title TEXT,
                    completed BOOLEAN,
                    ingested_at TIMESTAMP DEFAULT NOW()
                )
            """))
        
        # Write to a temporary table
        temp_table = f"{table_name}_temp"
        df.to_sql(temp_table, engine, if_exists="replace", index=False)
        
        # Upsert from temp to main table
        with engine.begin() as conn:
            conn.execute(text(f"""
                INSERT INTO {table_name} (userid, id, title, completed, ingested_at)
                SELECT userid, id, title, completed, ingested_at
                FROM {temp_table}
                ON CONFLICT (id) DO UPDATE SET
                    title = EXCLUDED.title,
                    completed = EXCLUDED.completed,
                    ingested_at = EXCLUDED.ingested_at
            """))
            
            # Drop temp table
            conn.execute(text(f"DROP TABLE {temp_table}"))
        
        print(f"✅ Loaded {len(df)} records into {table_name}")
        return len(df)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None
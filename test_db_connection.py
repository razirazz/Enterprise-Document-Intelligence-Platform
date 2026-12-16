from sqlalchemy import text

from enterprise_document_intelligence_platform.database.session import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database(), current_user"))
        print("Database connection successful!")
        print(result.fetchone())

except Exception as e:
    print("Database connection failed!")
    print(e)

finally:
    engine.dispose()
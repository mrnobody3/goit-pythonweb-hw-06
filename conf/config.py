import os

# Connection string for the PostgreSQL database running in Docker.
# Override via the DATABASE_URL environment variable if your container
# uses a different user / password / port / database name.
#
# The container can be started with:
#   docker run --name hw06-postgres -p 5432:5432 \
#       -e POSTGRES_PASSWORD=mysecretpassword -d postgres
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:mysecretpassword@localhost:5432/postgres",
)

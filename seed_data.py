# Simple script to run SQL seed against a running Postgres instance.
import os, sys, subprocess
db = os.getenv('DATABASE_URL','postgresql://postgres:postgres@localhost:5432/salon_db')
print('This script assumes a running Postgres. It will try to execute sql/seed.sql and sql/init.sql')
print('DB URL:', db)
print('Run manually: psql -h host -U user -d db -f sql/init.sql')

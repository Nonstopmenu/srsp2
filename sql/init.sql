-- Basic schema (Postgres)
CREATE TABLE IF NOT EXISTS "user" (
    id serial PRIMARY KEY,
    email varchar NOT NULL UNIQUE,
    hashed_password varchar NOT NULL,
    full_name varchar,
    role varchar DEFAULT 'client'
);

CREATE TABLE IF NOT EXISTS service (
    id serial PRIMARY KEY,
    name varchar NOT NULL,
    category varchar,
    price integer,
    duration_minutes integer,
    description text
);

CREATE TABLE IF NOT EXISTS master (
    id serial PRIMARY KEY,
    full_name varchar NOT NULL,
    specialization varchar,
    rating numeric
);

CREATE TABLE IF NOT EXISTS booking (
    id serial PRIMARY KEY,
    client_id integer REFERENCES "user"(id),
    master_id integer REFERENCES master(id),
    service_id integer REFERENCES service(id),
    start_time timestamptz NOT NULL,
    end_time timestamptz NOT NULL,
    status varchar DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS review (
    id serial PRIMARY KEY,
    client_id integer REFERENCES "user"(id),
    master_id integer REFERENCES master(id),
    rating integer,
    comment text,
    created_at timestamptz DEFAULT now()
);

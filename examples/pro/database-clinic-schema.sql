-- A clinic's scheduling schema (PostgreSQL), written for this eval.
CREATE TYPE visit_status AS ENUM ('booked', 'completed', 'cancelled', 'no_show');

CREATE TABLE clinic (
    clinic_id   serial PRIMARY KEY,
    name        varchar(80) NOT NULL UNIQUE,
    city        varchar(60) NOT NULL,
    opened_on   date NOT NULL
);

CREATE TABLE provider (
    provider_id serial PRIMARY KEY,
    clinic_id   integer NOT NULL REFERENCES clinic (clinic_id),
    first_name  varchar(40) NOT NULL,
    last_name   varchar(40) NOT NULL,
    specialty   varchar(20) NOT NULL CHECK (specialty IN ('family', 'pediatrics', 'cardiology', 'dermatology')),
    supervisor_id integer REFERENCES provider (provider_id)
);

CREATE TABLE patient (
    patient_id  bigserial PRIMARY KEY,
    first_name  varchar(40) NOT NULL,
    last_name   varchar(40) NOT NULL,
    birth_date  date NOT NULL,
    email       varchar(120) UNIQUE,
    phone       varchar(20)
);

CREATE TABLE appointment (
    appointment_id bigserial PRIMARY KEY,
    patient_id  bigint NOT NULL REFERENCES patient (patient_id),
    provider_id integer NOT NULL REFERENCES provider (provider_id),
    starts_at   timestamp NOT NULL,
    minutes     smallint NOT NULL CHECK (minutes BETWEEN 10 AND 120),
    status      visit_status NOT NULL DEFAULT 'booked',
    copay       numeric(7,2) CHECK (copay >= 0)
);

CREATE TABLE diagnosis (
    appointment_id bigint NOT NULL REFERENCES appointment (appointment_id) ON DELETE CASCADE,
    line_no     smallint NOT NULL,
    icd10_code  varchar(8) NOT NULL,
    PRIMARY KEY (appointment_id, line_no)
);

CREATE INDEX appointment_starts ON appointment (starts_at);

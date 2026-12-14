FROM postgres:16.16-bookworm@sha256:cd0e9518bda5f2ea667ff84d22795d089720c883f288e215d97ce57437e8ef37

COPY infrastructure/postgres/init.sql /docker-entrypoint-initdb.d/10-program-platform.sql

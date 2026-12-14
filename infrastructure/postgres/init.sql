\getenv app_password PROGRAM_PLATFORM_DB_APP_PASSWORD
\getenv migration_password PROGRAM_PLATFORM_DB_MIGRATION_PASSWORD

CREATE ROLE program_platform_app LOGIN PASSWORD :'app_password';
CREATE ROLE program_platform_migrator LOGIN PASSWORD :'migration_password';
ALTER DATABASE program_platform OWNER TO program_platform_migrator;
REVOKE ALL ON DATABASE program_platform FROM PUBLIC;
GRANT CONNECT ON DATABASE program_platform TO program_platform_app;

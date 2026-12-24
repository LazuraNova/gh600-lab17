-- Optional SQL*Plus exercise. Only run as GH600_LAB in a disposable local PDB.
-- This script replaces GH600_ROUTE and exits the SQL*Plus session.
whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
set serveroutput on size unlimited
set verify off
set define on
begin
  if sys_context('USERENV','SESSION_USER') <> 'GH600_LAB'
    or sys_context('USERENV','CURRENT_SCHEMA') <> 'GH600_LAB' then
    raise_application_error(-20001, 'Use the dedicated GH600_LAB user and schema.');
  end if;
end;
/
create or replace package gh600_route as
  function route_event(p_feed varchar2, p_state varchar2, p_ref varchar2)
    return varchar2;
end gh600_route;
/
show errors package gh600_route
@@baseline/route.pkb
show errors package body gh600_route
@@tests/check.sql BASE
@@src/route.pkb
show errors package body gh600_route
@@tests/check.sql CANDIDATE
prompt BOTH SUITES COMPLETED
exit success

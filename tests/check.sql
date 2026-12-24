declare
  l_stage constant varchar2(12) := '&1';
  l_failures pls_integer := 0;
  l_valid pls_integer;
  l_total pls_integer := 0;
  procedure check_case(p_id varchar2, p_feed varchar2, p_state varchar2,
                       p_ref varchar2, p_old varchar2, p_new varchar2) is
    l_expected varchar2(10);
    l_actual varchar2(100);
  begin
    l_total := l_total + 1;
    l_expected := case when l_stage = 'BASE' then p_old else p_new end;
    l_actual := gh600_route.route_event(p_feed, p_state, p_ref);
    if l_actual is null or l_actual <> l_expected then
      l_failures := l_failures + 1;
      dbms_output.put_line('FAIL ' || p_id || ' expected=' || l_expected ||
                           ' actual=' || nvl(l_actual, '<NULL>'));
    end if;
  end;
begin
  select count(*) into l_valid from user_objects
   where object_name = 'GH600_ROUTE'
     and object_type in ('PACKAGE', 'PACKAGE BODY') and status = 'VALID';
  if l_valid <> 2 then
    raise_application_error(-20002, 'Invalid package. Inspect USER_ERRORS.');
  end if;
  check_case('T01', 'A', 'ACTIVE', 'R-101', 'READY', 'READY');
  check_case('T02', 'A', 'ACTIVE', null, 'READY', 'REVIEW');
  check_case('T03', 'A', 'ACTIVE', '   ', 'READY', 'REVIEW');
  check_case('T04', 'B', 'ACTIVE', 'R-201', 'READY', 'READY');
  check_case('T05', 'B', 'ACTIVE', null, 'READY', 'READY');
  check_case('T06', 'A', 'CANCELLED', null, 'SKIP', 'SKIP');
  check_case('T07', 'B', 'CANCELLED', '   ', 'SKIP', 'SKIP');
  check_case('T08', 'A', 'ACTIVE', '  R-102  ', 'READY', 'READY');
  dbms_output.put_line(l_stage || ' tests=' || l_total || ' failed=' || l_failures);
  if l_failures <> 0 or l_total <> 8 then
    raise_application_error(-20003, 'Test suite did not pass');
  end if;
end;
/

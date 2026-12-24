create or replace package body gh600_route as
  function route_event(p_feed varchar2, p_state varchar2, p_ref varchar2)
    return varchar2 is
  begin
    if p_state = 'CANCELLED' then
      return 'SKIP';
    end if;
    if trim(p_ref) is null then
      return 'REVIEW';
    end if;
    return 'READY';
  end route_event;
end gh600_route;
/

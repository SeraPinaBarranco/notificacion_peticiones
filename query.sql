-- Sustituye esto por tu consulta real.
-- IMPORTANTE: el resultado debe incluir una columna llamada "email".
-- Los alias de columna deben coincidir exactamente con los placeholders
-- usados en body_template.txt  →  {nombre}, {fecha}, {monto}, etc.

/*Cambia las fechas en el WHERE para que sean placeholders*/
  select
        personalvi2_.numeroProfesional as numeroProfesional,
        case 
            when solicitudDias.autorizadoSN=1 then 'Sí' 
            else 'No' 
        end as autorizadoSn,
        case 
            when solicitudDias.denagadoSN=1 then 'Sí' 
            else 'No' 
        end as denegadoSn,
        to_char(solicitudDias.fechaSolicitada,
        'DD/MM/YYYY HH24:MI') as fechaSolicitada,
        DBMS_LOB.SUBSTR( solicitudDias.observaciones, 8192, 1 ) as observaciones,
        datocontac4_.txValor as email 
    from
        solicitudDias solicitudDias 
    left outer join
        Personal personal1_ 
            on solicitudDias.personal_id=personal1_.personal_id 
    left outer join
        PersonalView personalvi2_ 
            on personal1_.personal_id=personalvi2_.personal_id 
    left outer join
        Personal_Dato_Contacto personalda3_ 
            on personalvi2_.personal_id=personalda3_.personal_id 
    left outer join
        Dato_Contacto datocontac4_ 
            on personalda3_.datoContacto_id=datocontac4_.dc_id 
    where
      (
        datocontac4_.tipo_dato_contacto_id=28868 
        and solicitudDias.fechaSolicitada>=to_date(:start_date, 'DD/MM/YYYY HH24:MI:SS') 
        and solicitudDias.fechaSolicitada<to_date(:end_date, 'DD/MM/YYYY HH24:MI:SS')
      )
      
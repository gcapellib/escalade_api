create table voie
(
    id                   integer generated always as identity
        primary key,
    id_c2c               integer not null
        unique,
    nom                  text    not null,
    secteur              text,
    departement          text,
    cotation_globale     text,
    cotation_max         text,
    cotation_obligatoire text,
    equipement           text,
    hauteur_m            integer,
    latitude             double precision,
    longitude            double precision,
    url                  text
);

create table voie_orientation
(
    voie_id     integer not null
        references voie
            on delete cascade,
    orientation text    not null
        constraint voie_orientation_orientation_check
            check (orientation = ANY
                   (ARRAY ['N'::text, 'NE'::text, 'E'::text, 'SE'::text, 'S'::text, 'SW'::text, 'W'::text, 'NW'::text])),
    primary key (voie_id, orientation)
);

create table voie_massif
(
    voie_id  integer not null
        references voie
            on delete cascade,
    massif   text     not null,
    primary key (voie_id, massif)
);




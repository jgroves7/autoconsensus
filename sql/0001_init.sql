create table if not exists sources (
  id serial primary key,
  name text not null,
  base_url text not null,
  created_at timestamptz default now()
);

create table if not exists vehicles (
  id bigserial primary key,
  year int not null,
  make text not null,
  model text not null,
  trim text,
  body text,
  unique(year, make, model, coalesce(trim,''))
);

create table if not exists reviews (
  id bigserial primary key,
  vehicle_id bigint references vehicles(id) on delete cascade,
  source_id int references sources(id) on delete set null,
  source_url text,
  title text,
  body text,
  rating numeric(3,1),
  pros jsonb,
  cons jsonb,
  issues jsonb,
  sentiments jsonb,
  review_date date,
  created_at timestamptz default now()
);

create index if not exists idx_reviews_vehicle on reviews(vehicle_id);
create index if not exists idx_reviews_issues on reviews using gin(issues);


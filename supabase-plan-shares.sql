-- Pläne direkt an Freunde senden. Einmal im Supabase SQL-Editor ausführen.
create table if not exists public.plan_shares (
  id text primary key,
  from_id uuid not null,
  to_id uuid not null,
  from_name text,
  name text,
  code text not null,
  created_at timestamptz not null default now()
);
alter table public.plan_shares enable row level security;
create policy "ps_insert" on public.plan_shares for insert with check (auth.uid() = from_id);
create policy "ps_select" on public.plan_shares for select using (auth.uid() = from_id or auth.uid() = to_id);
create policy "ps_delete" on public.plan_shares for delete using (auth.uid() = to_id or auth.uid() = from_id);

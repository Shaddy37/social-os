-- Example Waitlist Table WITH Row-Level Security Enabled
CREATE TABLE IF NOT EXISTS waitlist (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text UNIQUE NOT NULL,
  source text DEFAULT 'direct',
  created_at timestamptz DEFAULT now()
);

ALTER TABLE waitlist ENABLE ROW LEVEL SECURITY;

-- Allow anonymous inserts (waitlist signup) ONLY; block public reads
CREATE POLICY "allow_public_waitlist_insert"
  ON waitlist FOR INSERT
  TO anon
  WITH CHECK (true);

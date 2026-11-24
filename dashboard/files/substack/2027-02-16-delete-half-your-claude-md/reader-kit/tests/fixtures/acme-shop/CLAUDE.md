# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains the Acme Shop storefront and admin panel. It is a full-stack TypeScript application that lets customers browse products, manage a cart and check out, and lets staff manage orders.

## Tech Stack

- We use Next.js 15 with the App Router, React 19 and TypeScript
- Prisma with PostgreSQL for the database, zod for validation
- Vitest for unit tests and Playwright for end-to-end tests

## Directory Structure

```
acme-shop/
├── src/
│   ├── api/          # API route handlers
│   │   ├── handlers/
│   │   └── schemas/
│   ├── gen/          # generated API client
│   ├── lib/          # shared helpers
│   └── legacy/       # old cart code
├── prisma/
│   └── migrations/
└── package.json
```

## Commands

- Install: `pnpm install`
- Dev server: `pnpm dev`
- Run all tests: `pnpm test`
- Run one test file: `pnpm vitest run path/to/file.test.ts`
- End-to-end tests: `pnpm run e2e`
- Build for production: `npm run build`
- Typecheck: `pnpm typecheck`
- Lint: `pnpm lint`
- Format: `pnpm format`

## Code Style

- Use 2-space indentation
- Always use single quotes for strings
- Use semicolons at the end of statements
- Sort imports alphabetically
- Use camelCase for variables and PascalCase for components

## Guidelines

You are an expert senior full-stack engineer. Think step by step before answering.

- Write clean, maintainable code
- Follow best practices
- Handle errors properly
- Make sure everything works before you finish
- Use the error helpers in `src/lib/errors.ts`, never throw raw strings
- `src/legacy/` is still live but don't copy its patterns into new code
- Shared formatting helpers live in `src/utils/format.ts`
- Integration tests need DATABASE_URL set, see .env.example

## IMPORTANT RULES

- NEVER read or print the .env file. It contains production secrets.
- NEVER edit files in `src/gen/`, they are generated from the OpenAPI spec and will be overwritten.
- You MUST NOT force push to main under any circumstances.
- Never change anything in `prisma/migrations/`. Create a new migration instead.

## API

- In src/api/ validate every request body with the zod schemas in `src/api/schemas/`, do not hand-roll checks
- In src/api/ every new endpoint needs an entry in openapi.yaml, CI fails without it

## Example handler

```ts
import { z } from 'zod';
import { OrderSchema } from '../schemas/order';
import { badRequest, notFound } from '../../lib/errors';

export async function getOrder(req: Request) {
  const id = new URL(req.url).searchParams.get('id');
  if (!id) return badRequest('missing id');
  const order = await db.order.findUnique({ where: { id } });
  if (!order) return notFound('order');
  const parsed = OrderSchema.safeParse(order);
  if (!parsed.success) return badRequest(parsed.error.message);
  return Response.json(parsed.data);
}
```

## Release

1. Make sure you are on main with a clean tree.
2. Run `pnpm test` and `pnpm typecheck`.
3. Bump the version in package.json and write the CHANGELOG entry.
4. Tag `v<version>` and push the tag.
5. Deploy from the CI pipeline, never from your machine.

## Mistakes Claude made before

- It used `fetch` directly in components instead of the hooks in `src/lib/`. Use the hooks.
- It wrote snapshot tests for API handlers. We do not use snapshots.

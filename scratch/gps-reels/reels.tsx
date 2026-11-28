import { createFileRoute, Link } from "@tanstack/react-router";
import { ExternalLink, Server, Star } from "lucide-react";
import { SITE } from "../lib/site";
import { REEL_LISTS, type ReelList, type ReelTool } from "../lib/reels";
import { PageCover } from "../components/page-cover";
import { SectionReveal } from "../components/section-reveal";
import { NewsletterSignup } from "../components/newsletter-signup";

const TITLE = "Every Link From My Reels: Free Tools and Repos | GoPickStack";
const DESCRIPTION =
  "Commented a keyword on a reel? Every tool, GitHub repo and prompt from Shadab's reels, with live star counts and the paid app each one replaces.";

export const Route = createFileRoute("/reels")({
  head: () => ({
    meta: [
      { title: TITLE },
      { name: "description", content: DESCRIPTION },
      // Link hub for DMs, not a ranking page. Links are still followed.
      { name: "robots", content: "noindex, follow" },
      { property: "og:title", content: TITLE },
      { property: "og:description", content: DESCRIPTION },
      { property: "og:url", content: `${SITE.url}/reels` },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
      { name: "twitter:title", content: TITLE },
      { name: "twitter:description", content: DESCRIPTION },
    ],
    links: [{ rel: "canonical", href: `${SITE.url}/reels` }],
  }),
  component: ReelsPage,
});

function formatChecked(date: string) {
  return new Date(`${date}T00:00:00Z`).toLocaleDateString("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
    timeZone: "UTC",
  });
}

function ToolRow({ tool, index }: { tool: ReelTool; index: number }) {
  return (
    <li className="flex flex-col gap-3 bg-card p-5 sm:flex-row sm:items-center sm:gap-6 sm:p-6">
      <span className="grid h-10 w-10 shrink-0 place-items-center rounded-full bg-highlight text-sm font-extrabold text-foreground">
        {index + 1}
      </span>
      <div className="min-w-0 flex-1">
        <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
          <a
            href={`https://github.com/${tool.repo}`}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 text-lg font-bold underline-offset-4 hover:underline"
          >
            {tool.name}
            <ExternalLink className="h-4 w-4 text-muted-foreground" aria-hidden="true" />
          </a>
          {tool.stars ? (
            <span className="inline-flex items-center gap-1 text-sm font-semibold text-muted-foreground">
              <Star className="h-3.5 w-3.5" aria-hidden="true" /> {tool.stars}
            </span>
          ) : null}
        </div>
        <p className="mt-1 text-sm leading-relaxed text-muted-foreground">{tool.note}</p>
        <p className="mt-1 text-xs text-muted-foreground">github.com/{tool.repo}</p>
      </div>
      {tool.insteadOf ? (
        <div className="shrink-0 text-sm">
          <span className="rounded-full border border-border px-3 py-1 font-semibold">
            Instead of {tool.insteadOf}
          </span>
          {tool.review ? (
            <Link
              to="/reviews/$slug"
              params={{ slug: tool.review }}
              className="mt-2 block text-xs font-semibold text-muted-foreground underline underline-offset-4"
            >
              Read our {tool.insteadOf} review
            </Link>
          ) : null}
        </div>
      ) : null}
    </li>
  );
}

function ReelSection({ list }: { list: ReelList }) {
  let count = 0;
  return (
    <section id={list.id} className="scroll-mt-24 border-t border-border">
      <div className="mx-auto max-w-4xl px-4 py-16 sm:px-6">
        <span className="rule-label">
          <span className="h-px w-8 bg-accent" /> Keyword: {list.keyword}
        </span>
        <h2 className="mt-4 text-3xl font-extrabold tracking-tight sm:text-4xl">{list.title}</h2>
        <p className="mt-3 max-w-2xl leading-relaxed text-muted-foreground">{list.intro}</p>
        <p className="mt-2 text-xs text-muted-foreground">
          GitHub stars checked {formatChecked(list.checked)}.
        </p>

        {list.groups?.map((group, gi) => (
          <div key={group.label ?? gi} className="mt-8">
            {group.label ? <h3 className="mb-3 text-lg font-bold">{group.label}</h3> : null}
            <ol className="grid gap-px overflow-hidden rounded-3xl border border-border bg-border">
              {group.tools.map((tool) => (
                <ToolRow key={tool.repo} tool={tool} index={count++} />
              ))}
            </ol>
          </div>
        ))}

        {list.prompts ? (
          <ol className="mt-8 grid gap-4">
            {list.prompts.map((p, i) => (
              <li key={p.name} className="rounded-3xl border border-border bg-card p-6">
                <h3 className="text-lg font-bold">
                  {i + 1}. {p.name}
                </h3>
                <p className="mt-2 select-all rounded-2xl bg-muted p-4 text-sm leading-relaxed">
                  {p.prompt}
                </p>
              </li>
            ))}
          </ol>
        ) : null}

        {list.selfHosted ? (
          <div className="mt-8 flex gap-4 rounded-3xl border border-border bg-highlight p-6">
            <Server className="mt-0.5 h-5 w-5 shrink-0" aria-hidden="true" />
            <p className="text-sm leading-relaxed">
              Want to run these yourself? Most of them run on one small virtual server. Before you
              pick a plan, read our{" "}
              <Link
                to="/reviews/$slug"
                params={{ slug: "hostinger" }}
                className="font-bold underline underline-offset-4"
              >
                Hostinger review
              </Link>{" "}
              and compare it on our{" "}
              <Link to="/best" className="font-bold underline underline-offset-4">
                best tools lists
              </Link>
              .
            </p>
          </div>
        ) : null}
      </div>
    </section>
  );
}

function ReelsPage() {
  return (
    <>
      <PageCover
        eyebrow="From the reels"
        title="Every link from my reels"
        lead="Commented a keyword on Instagram, TikTok or YouTube? Your list is below. Tap your keyword to jump straight to it."
      />

      <nav aria-label="Reel lists" className="mx-auto max-w-4xl px-4 pb-10 sm:px-6">
        <ul className="flex flex-wrap gap-2">
          {REEL_LISTS.map((list) => (
            <li key={list.id}>
              <Link
                to="/reels"
                hash={list.id}
                className="inline-flex items-center rounded-full border border-border bg-card px-4 py-2 text-sm font-bold hover:bg-highlight"
              >
                {list.keyword}
              </Link>
            </li>
          ))}
        </ul>
      </nav>

      {REEL_LISTS.map((list, i) => (
        <div key={list.id}>
          <ReelSection list={list} />
          {i === 1 ? (
            <SectionReveal className="border-t border-border bg-paper-glow">
              <div className="mx-auto max-w-3xl px-4 py-14 sm:px-6">
                <h2 className="text-2xl font-extrabold tracking-tight">
                  Get next week's lists by email
                </h2>
                <p className="mt-2 text-muted-foreground">
                  One email a week with every new list from the reels. No spam, unsubscribe anytime.
                </p>
                <div className="mt-6">
                  <NewsletterSignup />
                </div>
              </div>
            </SectionReveal>
          ) : null}
        </div>
      ))}

      <SectionReveal className="border-t border-border">
        <div className="mx-auto max-w-3xl px-4 py-16 text-center sm:px-6">
          <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">
            Building something with AI agents?
          </h2>
          <p className="mt-3 text-muted-foreground">
            ApePublish turns one idea into posts for every platform. The waitlist is open.
          </p>
          <a
            href="https://apepublish.com"
            target="_blank"
            rel="noopener noreferrer"
            className="mt-6 inline-flex items-center gap-2 rounded-full bg-primary px-6 py-3 text-sm font-bold text-primary-foreground"
          >
            Join the ApePublish waitlist
          </a>
          <p className="mt-8 text-xs text-muted-foreground">
            Some review pages include affiliate links. See our{" "}
            <Link to="/affiliate-disclosure" className="underline underline-offset-4">
              affiliate disclosure
            </Link>
            .
          </p>
        </div>
      </SectionReveal>
    </>
  );
}

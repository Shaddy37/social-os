/**
 * Link lists for Shadab's Instagram, TikTok and YouTube reels.
 * Each reel ends with "Comment KEYWORD" and the DM points to /reels#{id}.
 * Stars are GitHub counts on the date in `checked`. Newest list goes first.
 */

export interface ReelTool {
  name: string;
  /** GitHub owner/repo, used to build the repo link */
  repo: string;
  /** Rounded star count as shown in the reel, for example "136.4K" */
  stars?: string;
  /** One plain-English line on what it does */
  note: string;
  /** Paid tool it replaces, shown as "Instead of X" */
  insteadOf?: string;
  /** GoPickStack review slug for the paid tool, linked as /reviews/{slug} */
  review?: string;
}

export interface ReelGroup {
  label?: string;
  tools: ReelTool[];
}

export interface ReelPrompt {
  name: string;
  prompt: string;
}

export interface ReelList {
  /** Anchor id, used in DMs as gopickstack.com/reels#{id} */
  id: string;
  /** Word people comment on the reel */
  keyword: string;
  title: string;
  /** One or two sentences under the title */
  intro: string;
  /** Date the stars were checked, YYYY-MM-DD */
  checked: string;
  groups?: ReelGroup[];
  prompts?: ReelPrompt[];
  /** Show the "where to host it" note for self-hosted tools */
  selfHosted?: boolean;
}

export const REEL_LISTS: ReelList[] = [
  {
    id: "mac",
    keyword: "MAC",
    title: "8 free Mac apps that should come built in",
    intro:
      "Every app here is free and open source. Install the two or three that fix your daily annoyances, not all eight.",
    checked: "2026-11-28",
    groups: [
      {
        tools: [
          {
            name: "AltTab",
            repo: "lwouis/alt-tab-macos",
            stars: "16.6K",
            note: "Windows style app switching that shows every open window.",
          },
          {
            name: "Mos",
            repo: "Caldis/Mos",
            stars: "22.0K",
            note: "Smooth scrolling for any mouse, with separate settings per app.",
          },
          {
            name: "Maccy",
            repo: "p0deje/Maccy",
            stars: "22.5K",
            note: "Clipboard history you open with one shortcut.",
          },
          {
            name: "Ice",
            repo: "jordanbaird/Ice",
            stars: "30.1K",
            note: "Hides the menu bar icons you never click.",
          },
          {
            name: "Rectangle",
            repo: "rxhanson/Rectangle",
            stars: "30.4K",
            note: "Snap windows to halves and corners with keyboard shortcuts.",
          },
          {
            name: "MonitorControl",
            repo: "MonitorControl/MonitorControl",
            stars: "34.9K",
            note: "Brightness and volume keys that work on external displays.",
          },
          {
            name: "Stats",
            repo: "exelban/stats",
            stars: "43.7K",
            note: "CPU, memory, network and battery, live in your menu bar.",
          },
          {
            name: "IINA",
            repo: "iina/iina",
            stars: "47.3K",
            note: "A modern video player that opens MKV, AVI, WEBM and more.",
          },
        ],
      },
    ],
  },
  {
    id: "saas",
    keyword: "SAAS",
    title: "8 free tools that replace your startup's SaaS bill",
    intro:
      "Open source versions of the tools most startups pay for every month. You can use their hosted plans or run them yourself.",
    checked: "2026-11-28",
    selfHosted: true,
    groups: [
      {
        tools: [
          {
            name: "Documenso",
            repo: "documenso/documenso",
            stars: "15.9K",
            note: "Send contracts and collect e-signatures.",
            insteadOf: "DocuSign",
          },
          {
            name: "Chatwoot",
            repo: "chatwoot/chatwoot",
            stars: "40.7K",
            note: "Live chat, email and WhatsApp support in one inbox.",
            insteadOf: "Intercom",
            review: "intercom",
          },
          {
            name: "PostHog",
            repo: "PostHog/posthog",
            stars: "41.2K",
            note: "Product analytics, session replays and feature flags.",
            insteadOf: "Mixpanel",
            review: "posthog",
          },
          {
            name: "Twenty",
            repo: "twentyhq/twenty",
            stars: "61.6K",
            note: "A clean, modern CRM your team will actually open.",
            insteadOf: "Salesforce",
            review: "salesforce",
          },
          {
            name: "Plane",
            repo: "makeplane/plane",
            stars: "63.3K",
            note: "Issues, sprints and docs for product teams.",
            insteadOf: "Jira",
            review: "jira",
          },
          {
            name: "Coolify",
            repo: "coollabsio/coolify",
            stars: "66.9K",
            note: "Deploy apps and databases on your own server.",
            insteadOf: "Vercel",
            review: "vercel",
          },
          {
            name: "Hoppscotch",
            repo: "hoppscotch/hoppscotch",
            stars: "81.0K",
            note: "Test any API right in your browser.",
            insteadOf: "Postman",
            review: "postman",
          },
          {
            name: "Supabase",
            repo: "supabase/supabase",
            stars: "115.5K",
            note: "Postgres database, auth and storage in one project.",
            insteadOf: "Firebase",
            review: "supabase",
          },
        ],
      },
    ],
  },
  {
    id: "creator",
    keyword: "CREATOR",
    title: "20 best free AI tools for creators, sorted by what you make",
    intro: "Pick the row that matches your work and try one tool from it this weekend.",
    checked: "2026-11-28",
    groups: [
      {
        label: "Images",
        tools: [
          {
            name: "Stable Diffusion WebUI",
            repo: "AUTOMATIC1111/stable-diffusion-webui",
            stars: "165.4K",
            note: "The classic browser interface for Stable Diffusion.",
          },
          {
            name: "Fooocus",
            repo: "lllyasviel/Fooocus",
            stars: "54.0K",
            note: "Simple image generation with good defaults.",
          },
          {
            name: "Upscayl",
            repo: "upscayl/upscayl",
            stars: "53.4K",
            note: "Free desktop app that upscales images with AI.",
          },
          {
            name: "Real-ESRGAN",
            repo: "xinntao/Real-ESRGAN",
            stars: "37.7K",
            note: "Restores and upscales photos and video frames.",
          },
          {
            name: "InvokeAI",
            repo: "invoke-ai/InvokeAI",
            stars: "29.2K",
            note: "A creative studio for AI image work with a canvas.",
          },
        ],
      },
      {
        label: "Video",
        tools: [
          {
            name: "OpenCut",
            repo: "OpenCut-app/OpenCut",
            stars: "99.5K",
            note: "Free, open source video editor for web and desktop.",
          },
          {
            name: "LosslessCut",
            repo: "mifi/lossless-cut",
            stars: "46.5K",
            note: "Trim and cut video without re-encoding.",
          },
          {
            name: "Wan 2.2",
            repo: "Wan-Video/Wan2.2",
            stars: "19.0K",
            note: "Open video generation models from text or images.",
          },
          {
            name: "HunyuanVideo",
            repo: "Tencent-Hunyuan/HunyuanVideo",
            stars: "12.8K",
            note: "Tencent's open video generation model.",
          },
          {
            name: "LTX-Video",
            repo: "Lightricks/LTX-Video",
            stars: "11.5K",
            note: "Fast open video generation from Lightricks.",
          },
        ],
      },
      {
        label: "Voice",
        tools: [
          {
            name: "Coqui TTS",
            repo: "coqui-ai/TTS",
            stars: "46.3K",
            note: "Text to speech toolkit with many voices and languages.",
          },
          {
            name: "RVC",
            repo: "RVC-Project/Retrieval-based-Voice-Conversion-WebUI",
            stars: "39.4K",
            note: "Voice conversion trained on a small sample.",
          },
          {
            name: "Fish Speech",
            repo: "fishaudio/fish-speech",
            stars: "33.9K",
            note: "Open text to speech with voice cloning.",
          },
          {
            name: "Chatterbox",
            repo: "resemble-ai/chatterbox",
            stars: "28.2K",
            note: "Open text to speech model from Resemble AI.",
          },
          {
            name: "F5-TTS",
            repo: "SWivid/F5-TTS",
            stars: "15.7K",
            note: "Natural sounding text to speech research model.",
          },
        ],
      },
      {
        label: "Captions and audio",
        tools: [
          {
            name: "Whisper",
            repo: "openai/whisper",
            stars: "113.6K",
            note: "Speech recognition for captions and transcripts.",
          },
          {
            name: "Spleeter",
            repo: "deezer/spleeter",
            stars: "28.5K",
            note: "Splits vocals, drums and bass into separate tracks.",
          },
          {
            name: "Ultimate Vocal Remover",
            repo: "Anjok07/ultimatevocalremovergui",
            stars: "27.4K",
            note: "Desktop app that removes vocals from songs.",
          },
          {
            name: "faster-whisper",
            repo: "SYSTRAN/faster-whisper",
            stars: "27.1K",
            note: "A faster version of Whisper for long recordings.",
          },
          {
            name: "AudioCraft",
            repo: "facebookresearch/audiocraft",
            stars: "24.0K",
            note: "Meta's library with MusicGen for making music.",
          },
        ],
      },
    ],
  },
  {
    id: "offline",
    keyword: "OFFLINE",
    title: "8 free tools to run AI on your own laptop",
    intro:
      "Download a model once and these keep working with the Wi-Fi off. Your files never leave your computer.",
    checked: "2026-11-28",
    groups: [
      {
        tools: [
          {
            name: "Ollama",
            repo: "ollama/ollama",
            stars: "188.3K",
            note: "One command pulls a model and runs it on your machine.",
          },
          {
            name: "Open WebUI",
            repo: "open-webui/open-webui",
            stars: "159.7K",
            note: "A ChatGPT style chat screen for your local models.",
            insteadOf: "ChatGPT",
            review: "chatgpt",
          },
          {
            name: "ComfyUI",
            repo: "Comfy-Org/ComfyUI",
            stars: "149.0K",
            note: "Make images and video on your own GPU by wiring nodes.",
          },
          {
            name: "llama.cpp",
            repo: "ggml-org/llama.cpp",
            stars: "136.5K",
            note: "The engine under many local AI apps. Runs without a big GPU.",
          },
          {
            name: "GPT4All",
            repo: "nomic-ai/gpt4all",
            stars: "77.3K",
            note: "Desktop app that chats with your documents offline.",
          },
          {
            name: "AnythingLLM",
            repo: "Mintplex-Labs/anything-llm",
            stars: "68.7K",
            note: "Turns your files into a private assistant with agents.",
          },
          {
            name: "LocalAI",
            repo: "mudler/LocalAI",
            stars: "50.6K",
            note: "Copies the OpenAI API so your apps can use local models.",
          },
          {
            name: "Jan",
            repo: "janhq/jan",
            stars: "46.3K",
            note: "A ChatGPT alternative that runs fully offline.",
          },
        ],
      },
    ],
  },
  {
    id: "free",
    keyword: "FREE",
    title: "8 free apps that replace your paid subscriptions",
    intro: "Open source swaps for the apps most people pay for every month.",
    checked: "2026-11-28",
    selfHosted: true,
    groups: [
      {
        tools: [
          {
            name: "Excalidraw",
            repo: "excalidraw/excalidraw",
            stars: "136.4K",
            note: "Hand drawn style whiteboards you share with one link.",
            insteadOf: "Miro",
          },
          {
            name: "Stirling PDF",
            repo: "Stirling-Tools/Stirling-PDF",
            stars: "97.6K",
            note: "Merge, split, sign and OCR PDFs in your browser.",
            insteadOf: "Adobe Acrobat",
            review: "adobe-cc",
          },
          {
            name: "AFFiNE",
            repo: "toeverything/AFFiNE",
            stars: "79.6K",
            note: "Docs and an endless whiteboard in one app.",
            insteadOf: "Notion",
            review: "notion",
          },
          {
            name: "Vaultwarden",
            repo: "dani-garcia/vaultwarden",
            stars: "71.7K",
            note: "Your own password vault that works with the free Bitwarden apps.",
            insteadOf: "1Password",
            review: "1password",
          },
          {
            name: "Penpot",
            repo: "penpot/penpot",
            stars: "62.8K",
            note: "Open source design tool that hands developers real CSS.",
            insteadOf: "Figma",
            review: "figma",
          },
          {
            name: "Jellyfin",
            repo: "jellyfin/jellyfin",
            stars: "59.8K",
            note: "Stream your own movie folder to any TV or phone.",
            insteadOf: "Netflix",
          },
          {
            name: "Nextcloud",
            repo: "nextcloud/server",
            stars: "37.7K",
            note: "File sync and sharing on your own server.",
            insteadOf: "Google Drive",
          },
          {
            name: "Immich",
            repo: "immich-app/immich",
            stars: "120.3K",
            note: "Backs up your phone's photos to your own drive, face search included.",
            insteadOf: "Google Photos",
          },
        ],
      },
    ],
  },
  {
    id: "agents",
    keyword: "AGENTS",
    title: "20 best AI coding agents on GitHub, sorted by how you work",
    intro: "Do not switch agents every week. Pick your row and get really good at one.",
    checked: "2026-11-28",
    groups: [
      {
        label: "Live in the terminal",
        tools: [
          {
            name: "OpenCode",
            repo: "anomalyco/opencode",
            stars: "229.7K",
            note: "Open source coding agent for the terminal.",
          },
          {
            name: "Claude Code",
            repo: "anthropics/claude-code",
            stars: "157.3K",
            note: "Anthropic's agent that works in your terminal and repo.",
            review: "claude",
          },
          {
            name: "Codex",
            repo: "openai/codex",
            stars: "136.7K",
            note: "OpenAI's lightweight coding agent for the terminal.",
          },
          {
            name: "Gemini CLI",
            repo: "google-gemini/gemini-cli",
            stars: "109.3K",
            note: "Google's open source agent for the terminal.",
          },
          {
            name: "Aider",
            repo: "Aider-AI/aider",
            stars: "50.3K",
            note: "Pair programming in your terminal with git built in.",
          },
        ],
      },
      {
        label: "Never leave your editor",
        tools: [
          {
            name: "Zed",
            repo: "zed-industries/zed",
            stars: "95.9K",
            note: "Fast code editor with AI agents built in.",
          },
          {
            name: "Cline",
            repo: "cline/cline",
            stars: "72.0K",
            note: "Autonomous coding agent inside VS Code.",
          },
          {
            name: "Continue",
            repo: "continuedev/continue",
            stars: "36.6K",
            note: "Open source AI assistant for VS Code and JetBrains.",
          },
          {
            name: "Tabby",
            repo: "TabbyML/tabby",
            stars: "33.9K",
            note: "Self-hosted AI coding assistant for your team.",
          },
          {
            name: "Kilo Code",
            repo: "Kilo-Org/kilocode",
            stars: "28.1K",
            note: "Open source agent for VS Code with many models.",
          },
        ],
      },
      {
        label: "Hand off the whole ticket",
        tools: [
          {
            name: "OpenHands",
            repo: "OpenHands/OpenHands",
            stars: "94.5K",
            note: "Agents that write code, run commands and browse.",
          },
          {
            name: "Goose",
            repo: "aaif-goose/goose",
            stars: "57.1K",
            note: "Extensible agent that installs, edits and tests.",
          },
          {
            name: "SWE-agent",
            repo: "SWE-agent/SWE-agent",
            stars: "20.9K",
            note: "Takes a GitHub issue and tries to fix it.",
          },
          {
            name: "Devika",
            repo: "stitionai/devika",
            stars: "19.5K",
            note: "Agentic engineer that plans, researches and codes.",
          },
          {
            name: "Plandex",
            repo: "plandex-ai/plandex",
            stars: "15.9K",
            note: "Terminal agent built for large, multi-file tasks.",
          },
        ],
      },
      {
        label: "An app from one prompt",
        tools: [
          {
            name: "Open Lovable",
            repo: "firecrawl/open-lovable",
            stars: "29.0K",
            note: "Clone and rebuild any website as a React app.",
          },
          {
            name: "Onlook",
            repo: "onlook-dev/onlook",
            stars: "28.0K",
            note: "Visual editor for React apps, Cursor for designers.",
          },
          {
            name: "Dyad",
            repo: "dyad-sh/dyad",
            stars: "22.5K",
            note: "Local, open source AI app builder.",
          },
          {
            name: "Bolt",
            repo: "stackblitz/bolt.new",
            stars: "16.6K",
            note: "Prompt, run, edit and deploy full-stack apps.",
          },
          {
            name: "Llama Coder",
            repo: "Nutlope/llamacoder",
            stars: "7.2K",
            note: "Open source app generator built on open models.",
          },
        ],
      },
    ],
  },
  {
    id: "plugins",
    keyword: "PLUGINS",
    title: "30 best Claude Code plugins, sorted by the job they do",
    intro:
      "Do not install all 30. Pick one row, add one plugin, and read the repo before you run it.",
    checked: "2026-11-28",
    groups: [
      {
        label: "Senior dev skills",
        tools: [
          {
            name: "Superpowers",
            repo: "obra/superpowers",
            stars: "322.1K",
            note: "Agentic skills framework and a way of working for coding agents.",
          },
          {
            name: "Matt Pocock Skills",
            repo: "mattpocock/skills",
            stars: "327.6K",
            note: "Skills for real engineers from Matt Pocock's agents setup.",
          },
          {
            name: "ECC",
            repo: "affaan-m/ECC",
            stars: "312.2K",
            note: "Performance system and harness for coding agents.",
          },
          {
            name: "Karpathy Skills",
            repo: "multica-ai/andrej-karpathy-skills",
            stars: "236.5K",
            note: "A CLAUDE.md based on Andrej Karpathy's notes on coding agents.",
          },
          {
            name: "Ponytail",
            repo: "DietrichGebert/ponytail",
            stars: "200.3K",
            note: "Makes your agent think like the laziest senior developer.",
          },
          {
            name: "Agent Skills",
            repo: "addyosmani/agent-skills",
            stars: "120.9K",
            note: "Production grade engineering skills from Addy Osmani.",
          },
        ],
      },
      {
        label: "Research",
        tools: [
          {
            name: "Graphify",
            repo: "Graphify-Labs/graphify",
            stars: "154.4K",
            note: "Turns any codebase into a knowledge graph you can query.",
          },
          {
            name: "Agent Reach",
            repo: "Panniantong/Agent-Reach",
            stars: "112.7K",
            note: "Lets your agent read the whole internet.",
          },
          {
            name: "Understand Anything",
            repo: "Egonex-AI/Understand-Anything",
            stars: "94.8K",
            note: "Turns code into an interactive graph you can explore.",
          },
          {
            name: "Last 30 Days",
            repo: "mvanhorn/last30days-skill",
            stars: "76.5K",
            note: "Researches a topic across Reddit, X, YouTube and Hacker News.",
          },
          {
            name: "Career Ops",
            repo: "career-ops-hq/career-ops",
            stars: "85.3K",
            note: "Open source AI job search agent.",
          },
          {
            name: "REA",
            repo: "morluto/rea",
            stars: "481.7K",
            note: "Reverse engineer apps and binaries with agents.",
          },
        ],
      },
      {
        label: "Big projects",
        tools: [
          {
            name: "gstack",
            repo: "garrytan/gstack",
            stars: "142.9K",
            note: "Garry Tan's Claude Code setup with 23 engineering tools.",
          },
          {
            name: "Caveman",
            repo: "JuliusBrussee/caveman",
            stars: "123.4K",
            note: "Shorter answers and smaller tool output, fewer tokens.",
          },
          {
            name: "Claude-Mem",
            repo: "thedotmack/claude-mem",
            stars: "120.3K",
            note: "Memory that carries across sessions.",
          },
          {
            name: "Headroom",
            repo: "headroomlabs-ai/headroom",
            stars: "81.0K",
            note: "Compresses logs, files and tool output before they hit the model.",
          },
          {
            name: "GSD",
            repo: "gsd-build/get-shit-done",
            stars: "64.1K",
            note: "Spec driven development and context engineering for Claude Code.",
          },
          {
            name: "BMAD Method",
            repo: "bmad-code-org/BMAD-METHOD",
            stars: "55.8K",
            note: "An agile method for building with AI agents.",
          },
        ],
      },
      {
        label: "Design",
        tools: [
          {
            name: "UI UX Pro Max",
            repo: "nextlevelbuilder/ui-ux-pro-max-skill",
            stars: "155.3K",
            note: "Design knowledge for professional UI and UX.",
          },
          {
            name: "Taste",
            repo: "Leonxlnx/taste-skill",
            stars: "122.5K",
            note: "Gives coding agents art direction and design taste.",
          },
          {
            name: "Archify",
            repo: "tt-a1i/archify",
            stars: "101.2K",
            note: "Turns plans or codebases into interactive diagrams.",
          },
          {
            name: "Impeccable",
            repo: "pbakaus/impeccable",
            stars: "117.3K",
            note: "Design vocabulary, polish and critique for your agent.",
          },
          {
            name: "PPT Master",
            repo: "hugohe3/ppt-master",
            stars: "80.9K",
            note: "Turns documents into real PowerPoint decks with animations.",
          },
          {
            name: "Diagram Design",
            repo: "cathrynlavery/diagram-design",
            stars: "74.7K",
            note: "Editorial style diagrams for coding agents.",
          },
        ],
      },
      {
        label: "Writing and video",
        tools: [
          {
            name: "Skills by Anthropic",
            repo: "anthropics/skills",
            stars: "201.7K",
            note: "Anthropic's public repo of Agent Skills.",
          },
          {
            name: "OpenMontage",
            repo: "OpenMontageInc/OpenMontage",
            stars: "84.0K",
            note: "Agentic video production pipelines and skills.",
          },
          {
            name: "HyperFrames",
            repo: "heygen-com/hyperframes",
            stars: "91.8K",
            note: "Open source AI video editor for Claude Code and Codex.",
          },
          {
            name: "Humanizer",
            repo: "blader/humanizer",
            stars: "74.5K",
            note: "Removes signs of AI writing from your drafts.",
          },
          {
            name: "I Have ADHD",
            repo: "ayghri/i-have-adhd",
            stars: "62.4K",
            note: "Stops your agent from burying the answer.",
          },
          {
            name: "Marketing Skills",
            repo: "coreyhaines31/marketingskills",
            stars: "63.1K",
            note: "Marketing skills for Claude Code and other agents.",
          },
        ],
      },
    ],
  },
  {
    id: "animate",
    keyword: "ANIMATE",
    title: "10 Claude animation styles, one prompt each",
    intro:
      "Paste a prompt into Claude, ask for a single HTML file, then open it in your browser and screen record it. Swap the subject for your own product.",
    checked: "2026-11-27",
    prompts: [
      {
        name: "Globe arcs",
        prompt:
          "Write one self-contained HTML file (canvas, no libraries) that draws a slowly rotating dotted globe on a dark navy background. Animate glowing arcs between 6 cities and a counter in the corner that counts from 25 to 38 countries. 9:16 layout, smooth 8 second loop.",
      },
      {
        name: "Turntable",
        prompt:
          "Write one self-contained HTML file with a CSS 3D product turntable: a cylindrical speaker on a round platform rotating 360 degrees under a soft spotlight. Fade in 4 spec labels (waterproof, 360 sound, 40 h battery, weight) with thin leader lines. 9:16, 8 second loop.",
      },
      {
        name: "Hologram",
        prompt:
          "Write one self-contained HTML file that draws an isometric warehouse as cyan glowing wireframe boxes on black, with a scan line sweeping across. Make one box pulse red with a small label. Use canvas, 9:16, 6 second loop.",
      },
      {
        name: "Flat cartoon",
        prompt:
          "Write one self-contained HTML file with an SVG flat cartoon office: a worker in a suit panics as a chart on the whiteboard drops, papers fly and sweat drops appear. Bold flat colors, no gradients, 9:16, 6 second loop.",
      },
      {
        name: "3D map route",
        prompt:
          "Write one self-contained HTML file that draws an isometric city of white blocks on light grey. Animate a blue delivery route drawing itself through the streets with 3 labeled pins and a slow camera pan. Canvas, 9:16, 8 second loop.",
      },
      {
        name: "Billboard",
        prompt:
          "Write one self-contained HTML file with a night highway scene: red and white light trails streaming past and a glowing roadside billboard that flickers on and shows a bold sale headline. Canvas, 9:16, 6 second loop.",
      },
      {
        name: "Ink doodle",
        prompt:
          "Write one self-contained HTML file in a hand drawn ink style on paper: a stick figure relaxing on a park bench under a tree, with a crossed out phone floating above and a small sign. Make the lines wobble slightly every few frames. SVG, 9:16, 6 second loop.",
      },
      {
        name: "Glow world",
        prompt:
          "Write one self-contained HTML file with a deep purple space scene, a glowing isometric grid floor and floating crystal shapes that bob up and down. One crystal opens to reveal a soft light. Canvas, 9:16, 8 second loop.",
      },
      {
        name: "3D teardown",
        prompt:
          "Write one self-contained HTML file that shows an exploded isometric keyboard: five layers (keycaps, switches, plate, PCB, case) slide apart vertically with numbered labels, then click back together. Canvas, black background, 9:16, 8 second loop.",
      },
      {
        name: "Iceberg dive",
        prompt:
          "Write one self-contained HTML file with an iceberg in the ocean. The camera pans from the small tip above water down to the huge part below, revealing labels: the result, failed attempts, late nights, the system. Canvas, 9:16, 8 second loop.",
      },
    ],
  },
  {
    id: "stars",
    keyword: "STARS",
    title: "9 fastest growing GitHub repos this month",
    intro: "Every repo here was created in the last 30 days, so every star is new.",
    checked: "2026-11-27",
    groups: [
      {
        tools: [
          {
            name: "Craft Anything",
            repo: "storytold/craft-anything",
            stars: "44.4K",
            note: "Studies any app, then coding agents rebuild a clean copy.",
          },
          {
            name: "DeepSeek Superagent",
            repo: "deepseek-ai/dsh-superagent-prototype",
            stars: "24.7K",
            note: "A coding agent that opens pull requests on its own.",
          },
          {
            name: "Unslop",
            repo: "heydamir/unslop",
            stars: "22.4K",
            note: "A Claude Code and Codex skill that fixes UI that looks AI-made.",
          },
          {
            name: "Kiri",
            repo: "libracoder/kiri",
            stars: "13.9K",
            note: "Containers on Mac, Windows and Linux with a built-in tunnel.",
          },
          {
            name: "Jane Street Agent Skills",
            repo: "janestreet/agent_skills",
            stars: "12.0K",
            note: "Agent skills from Jane Street, including a Socratic tutor.",
          },
          {
            name: "Rust Anything",
            repo: "erkamyaman/rust-anything",
            stars: "10.5K",
            note: "Rewrites your app in Rust, then checks it behaves the same.",
          },
          {
            name: "Mika",
            repo: "wangzan101/Mika",
            stars: "10.1K",
            note: "An AI agent that taps through Android apps for you.",
          },
          {
            name: "PixelFX",
            repo: "patch-gg/pixelfx",
            stars: "9.6K",
            note: "Pixel-art effects plus a Claude Code skill to make new ones.",
          },
          {
            name: "VIctory",
            repo: "Marvisak/VIctory",
            stars: "13.6K",
            note: "Runs GTA VI on PC from your own game files.",
          },
        ],
      },
    ],
  },
];

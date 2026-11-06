# Media + copy for the Nov 6 and Nov 7 posts (pushed Nov 6, 11:45 PKT)

Each post folder now has:
- media/: the LinkedIn GIF, the MP4 (Instagram/Facebook motion), the poster PNG (2x). Fri also has facebook-claude-certificates.png (FB static, 4:5, 2160x2700).
- copy/: copy-paste-ready plain text, numbered in posting order. LinkedIn and Facebook files carry U+2800 (invisible) on blank lines so the spacing survives the paste. X file has normal blank lines.
- src/: the render source. certs.html / gifs.html are driven by window.at(t); frames.mjs renders 24 fps frames, rr.mjs one still (rr.mjs file.html out.png final 2). certs-fb.html = the FB still (keyboard swapped for the 3-step badge strip). Fonts load from Brain's font folder (/opt/sd-google-fonts/...): on another computer point the @font-face lines at local Space Grotesk, DM Sans and JetBrains Mono.

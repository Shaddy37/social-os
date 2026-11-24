# meeting-to-tasks (local)

Record a meeting, transcribe it on your own machine, and get tasks where every line points at the moment it was said.

1. Audio in:     python3 bin/prep_audio.py call.mp4            (any Zoom/Meet/Teams/phone recording -> 16 kHz mono WAV, needs ffmpeg)
2. Transcribe:   python3 bin/transcribe.py call.16k.wav --model small   (faster-whisper; or --backend whispercpp --model ggml-small.en.bin)
3. Tasks:        give prompts/01-meeting-to-tasks.md to Claude Code or Cowork
4. Check:        python3 bin/check_tasks.py call-transcript/transcript.json call-transcript/meeting-notes.md
5. Export:       python3 bin/export_tasks.py call-transcript/meeting-notes.md --meeting-date 2027-02-22   -> tasks.csv for ClickUp, Asana, Trello, Notion, Sheets

What stays local: the audio and the transcription (steps 1, 2, 4, 5). What does not: step 3 sends the transcript TEXT to the model you use, like any chat. Remove names or numbers first if that matters.

The checker fails any bullet whose quote is not word for word in the transcript within 20 seconds of its timestamp, any owner whose name was never said, and any due date nobody said near that moment. Practice mode (--practice, on practice/standup-2027-02-22.json) adds 10 traps: a "maybe" that is not a task, a joke, a "someone should" with no owner, a person who receives something but owns nothing.

What it cannot catch outside practice: an owner who was named in the meeting but did not take the task. Read the Action items once.

Install for step 2: pip install faster-whisper  (first run downloads the model; after that add --offline). Model sizes: tiny, base, small, medium, large-v3, plus English-only .en versions. small is a good start on a laptop CPU.

Tests: python3 -m unittest discover -s tests   (14 tests; one needs ffmpeg). Not tested here: a real transcription run, because the test machine had no Whisper model. Your first real run is the test: record 60 seconds, transcribe, read transcript.md.

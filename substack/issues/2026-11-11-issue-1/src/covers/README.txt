COVER SOURCE

These are generated editorial scenes, not screenshots of a real build.
Original scene images: GPT Image 2.5 Sunburst.
Original motion clips: Seedance 2.5, requested silent, 5 seconds.
Final composition: actual logos placed by code, not generated brand marks.

The original animation returned 1280x720 despite an adaptive-ratio request.
Final outputs were centered/cropped to 14:10 (896x640) and loop-blended.
Both choices remain available; riso is only the working layout choice.

To reproduce the placement source (requires Python, Pillow, numpy, ffmpeg):
1. Work in this folder.
2. Make f1/ and f3/.
3. ffmpeg -i anim1.mp4 f1/%03d.png
4. ffmpeg -i anim3.mp4 f3/%03d.png
5. python anim2.py
6. p1/ and p3/ hold the 896x640 composited frames.
7. Final animation encoding used 24fps MP4; GIF uses 10fps and a 128-color
   palette with bayer dithering. No soundtrack.

The source script's optional font/render helpers may need the same Pillow
and SVG dependencies as the original build. Final outputs are already in images/.

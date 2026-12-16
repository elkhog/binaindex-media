# Topic post (17:00) + topic video (20:00) templates
Copy this folder to a work folder, edit ONLY post-content.js / video-content.js (and photo.jpg), never push drafts here.
- Post 1080x1350: `node shot.js post.png`. It prints OVERFLOW if the text is too long.
- Video 1080x1920: save one voiceover WAV per scene as vo/0.wav, vo/1.wav ... then `python3 voice.py [tempo]` (trims, writes voice.wav + durs.js = scene lengths), `node vid.js stills` (check stills/), `node vid.js` (frames/), then
  `ffmpeg -framerate 30 -i frames/f%05d.jpg -i voice.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart out.mp4`
Scene keys: ar/en headline, num circle, big/big_en card, note/note_en, list[], src/src_en, type:'outro'. Every text has Arabic + English.

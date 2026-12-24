# Step 1 · Materials

## What to ask for

Ask once, in one message, for everything that exists:

- The teacher's code files from the lesson (and any "solution" file for the previous homework).
- Slides or notes.
- The homework description for this lesson.
- The student's previous homework.
- The lesson recording (video or audio), if there is one.

If something doesn't exist (for example the teacher forgot to record), go on without it. Don't keep asking.

## Study order

1. Read every code file top to bottom. Note each new method, keyword or idea the first time it appears.
2. Read the slides. Note topics that are only on slides.
3. If there is a recording, transcribe it and read the transcript:
   - Where the lesson reviews the previous homework, note what the teacher praised, what they called wrong and what they asked students to do differently.
   - Note warnings ("a common mistake is..."), and anything the teacher repeated.
   - Note topics the teacher showed that are not in the files.
4. Read the homework description and note which lesson topics each task needs.

## The lesson program

Write a numbered topic list in the order the teacher taught it (the order of the recording, or of the files if there is no recording). Each topic is small enough for one message. Split big ones: `5.1 Set: creating`, `5.2 Set: add/has/delete`.

Mark which topics the homework needs. Nothing on the list is skipped as "optional".

## Transcribing

`scripts/transcribe.py` uses [faster-whisper](https://github.com/SYSTRAN/faster-whisper) on CPU. A 3-hour lesson takes about an hour with the `small` model.

```bash
pip install faster-whisper numpy
ffmpeg -i lesson.mp4 -ac 1 -ar 16000 lesson.wav
python scripts/transcribe.py lesson.wav --language ru --out lesson-transcript.txt
```

Set `--language` to the teacher's language. If the run is cut off, start again from where it stopped with `--offset <seconds>`; the script appends to the output file.

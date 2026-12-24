# Lesson Tutor

An open-source AI skill that teaches a student one course lesson at a time, and helps with the homework **without writing it for them**.

Made by Jessy Gray. MIT license.

[На русском](#на-русском) · [Quick start](#quick-start) · [How it works](#how-it-works)

## How it works

Every lesson goes through the same four steps, in the same order:

| Step | What the AI does |
| --- | --- |
| **1 · Materials** | Reads the teacher's code, slides and homework first. If there's a lesson video, it transcribes the audio and uses it too. If there isn't, it builds the lesson program from the code files. |
| **2 · Review** | Checks the student's **previous** homework against what the teacher showed: what's good, what's wrong, how the teacher did it. |
| **3 · Teach** | Teaches the lesson one topic per message, with a checklist, small code pieces, a step table and a "Got it / I have a question" check after each topic. |
| **4 · Homework** | Sends the new tasks one at a time (the teacher's words, a translation, then hints). **The student writes the code.** The AI runs it and gives the next hint. |

Rules it always follows: one approach only, every new word explained before it's used, nothing the teacher showed is skipped, and the student's files are never changed.

## Quick start

The skill is the folder [`skills/lesson-tutor`](skills/lesson-tutor). It uses the open [Agent Skills](https://agentskills.io) format (`SKILL.md`), which most AI coding tools read.

### Any agent, one command

```bash
npx skills add JessyGray/lesson-tutor
```

### Claude Code

```bash
git clone https://github.com/JessyGray/lesson-tutor.git
cp -r lesson-tutor/skills/lesson-tutor ~/.claude/skills/
```

### Claude.ai (web and desktop)

1. Zip the `skills/lesson-tutor` folder.
2. **Settings → Capabilities → Skills → Upload skill**, and pick the zip.
3. Start a chat: *"I missed a lesson, here are the files"* and attach them.

### ChatGPT and Gemini (web)

Create a Custom GPT or a Gemini Gem from the files in [`gpt/`](gpt). See the [setup guide](gpt/README.md).

### Cursor, GitHub Copilot, Codex, Gemini CLI

Copy `skills/lesson-tutor` into the skills folder your tool reads:

| Tool | Folder |
| --- | --- |
| Cursor | `.cursor/skills/` in your project |
| GitHub Copilot (VS Code, CLI) | `.github/skills/` in your project |
| OpenAI Codex | `.agents/skills/` in your project, or `~/.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/`, or run `gemini skills install` |

### CodeRabbit

CodeRabbit reviews pull requests, so it can't teach a lesson. It can do the homework-review part the Lesson Tutor way: hints, not fixes. Copy [`coderabbit/.coderabbit.yaml`](coderabbit/.coderabbit.yaml) to the root of your homework repository.

## Using it

Put the lesson files and the video in one folder, open an AI tool that can run commands (Claude Code, Codex, Cursor, Copilot, Gemini CLI) in that folder, and say *"teach me this lesson"*. The AI transcribes the video itself.

## Transcribing a lesson video by hand

[`scripts/transcribe.py`](skills/lesson-tutor/scripts/transcribe.py) uses faster-whisper on a normal CPU (a 3-hour lesson takes about an hour):

```bash
pip install faster-whisper numpy
ffmpeg -i lesson.mp4 -ac 1 -ar 16000 lesson.wav
python skills/lesson-tutor/scripts/transcribe.py lesson.wav --language ru --out transcript.txt
```

## На русском

**Lesson Tutor** — это AI-скилл, который учит студента по одному уроку за раз. Он помогает с домашним заданием, но **не пишет его за студента**.

Каждый урок проходит в 4 шага, всегда в одном порядке:

1. **Материалы.** Сначала изучаются код преподавателя, слайды и домашнее задание. Если есть видео урока, его аудио переводится в текст. Если видео нет, программа урока строится по файлам с кодом.
2. **Проверка прошлого ДЗ.** Что хорошо, что неправильно, как это сделал преподаватель.
3. **Урок.** Одна тема в сообщении, список тем с `[x]`, код небольшими частями, таблица шагов и в конце «Понятно / Есть вопрос».
4. **Новое ДЗ.** Задачи по одной: точные слова преподавателя, перевод, потом подсказки. **Код пишет сам студент.**

**Как пользоваться:** скачайте файлы урока вместе с видео в одну папку, откройте в ней Claude Code, Codex или Cursor и напишите «объясни мне этот урок». ИИ сам переведёт видео в текст.

Установка описана выше в разделе [Quick start](#quick-start). ИИ отвечает на языке студента.

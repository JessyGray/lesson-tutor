# ChatGPT and Gemini setup

## ChatGPT: Custom GPT

Takes about 5 minutes. Creating a GPT needs a paid ChatGPT plan.

1. Open [chatgpt.com/gpts/editor](https://chatgpt.com/gpts/editor) and choose **Configure**.
2. **Name:** Lesson Tutor. **Description:** Teaches one lesson at a time, reviews your last homework and helps with the new one without writing it for you.
3. **Instructions:** paste everything from [`instructions.md`](instructions.md).
4. **Knowledge:** upload the four files in [`skills/lesson-tutor/references/`](../skills/lesson-tutor/references).
5. **Capabilities:** turn on Code Interpreter (it runs the student's code to check it).
6. **Conversation starters:**
   - I missed a lesson, here are the files
   - Check my last homework
   - Help me with the new homework, but don't write it

## ChatGPT: Skills

Where your ChatGPT workspace has Skills turned on, you can upload the `skills/lesson-tutor` folder as a skill instead (ChatGPT reads the same SKILL.md format).

## Gemini: Gem

1. Open [gemini.google.com](https://gemini.google.com) → **Gems** → **New Gem**.
2. Paste [`instructions.md`](instructions.md) as the instructions.
3. Add the four reference files as knowledge.

## Anything else

For any other assistant, paste `instructions.md` as the system prompt or custom instructions.

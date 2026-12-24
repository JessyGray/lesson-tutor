# Step 3 · Teach the lesson

## Message shape

Every topic is one message:

```
Lesson 18
[x] 1. slice vs splice
[x] 2. get (getters)
[ ] 3. Set      <- now
[ ] 4. Map
[ ] 5. for...of

## 3. Set
...the explanation...

Got it / I have a question
```

Re-show the list at the top of every message so the student never scrolls up. Fold any extra note into the topic message instead of sending it separately.

## Explanation method

Based on worked examples, subgoal labels and cognitive-load research. Use it for every topic.

1. **The problem first.** Open with what we want and why, in plain words, before any code. "We have a list of names with repeats and want each name once."
2. **One new idea per message.** If a topic has several ideas, split it into parts (3.1, 3.2...), each with its own check question.
3. **Build the code in small pieces.** Show 1 to 3 lines, then explain every word of them in full sentences under the code. No short inline comments like `// dup rejected` instead of an explanation.
4. **Name each step plainly.** "Step 1: we create an empty list." "Step 2: we go through every name."
5. **Trace one real call in a table.** Pick one call from the teacher's code and show what happens line by line:

   | Step | Line | Value |
   | --- | --- | --- |
   | 1 | `const s = new Set()` | `s` is empty |
   | 2 | `s.add('Ann')` | `{'Ann'}` |
   | 3 | `s.add('Ann')` | still `{'Ann'}`, repeats are ignored |

6. **Show the output.** Every code block is followed by what it prints.
7. **Analogy last**, after the code is understood, in one or two sentences.
8. **Never use a word that hasn't been explained.** The first time a method, keyword or term appears, explain it on its own before using it:
   - what the name means (`hasOwn` = "has its own"),
   - the syntax,
   - what it returns,
   - a two-line example.

## Reading code

If the student struggles to read code, teach reading before writing: add `console.log` (or `print`) lines to see values, and trace with step tables.

## Exercises

When the student asks for an example to try, give one small task on the current topic only, and let them write it. Check it by running it.

## Pace

Wait for "Got it" before the next topic. On "I have a question", answer that question only, then ask again.

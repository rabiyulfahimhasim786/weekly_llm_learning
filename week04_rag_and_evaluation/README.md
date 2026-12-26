# Week 4: RAG and evaluation

**Goal:** answer questions from documents, and prove with numbers that a change made things better.

This is the most important week. Most people build RAG. Fewer can say how well theirs works.

## Ideas to understand

- **RAG:** search first, then give the model the best chunks and ask it to answer only from them.
- **Two places to fail:** search can miss the right chunk, or the model can misuse a good one. Measure them separately.
- **Hit rate:** how often the text that holds the answer is among the top results. It needs no LLM, so it is free.
- **Unanswerable questions:** 5 of the 20 have no answer in the policies. A good system says so.
- **Evaluation set:** fixed questions with known answers. Change one thing, run it again, compare.

## Sessions

1. **TODO 1 and 2.** Write the prompt and `answer()`.
2. **TODO 3 and 4.** Write `hit_rate()` and `grade()`.
3. **Measure search.** Run `python -m week04_rag_and_evaluation.evaluate`. Which chunk size is best?
4. **Measure answers.** Add `--answers`. For each WRONG line, decide whether search or the model failed.

A WRONG line can also mean the grader is too strict, such as "three thousand" instead of "3,000". Read the answers, not only the score.

A bigger chunk size can look better only because 4 big chunks cover more of the text. They also cost more tokens, so weigh the score against the size.

OpenRouter's free models allow 50 requests a day until you have bought 10 credits, so one `--answers` run uses 20 of them. Run it when you have a reason to.

## Go further

- Add 5 questions of your own to `data/eval/questions.json`.
- Change `k` from 4 to 2, then to 8. What happens to the score?

## Quiz

1. The answer is wrong and the right text was not in the results. What do you fix?
2. Why include questions with no answer?
3. Your score rises from 14 to 15 out of 20. Is the change proven?

<details><summary>Answers</summary>

1. Search: chunks, embedding model or `k`. A better prompt cannot help.
2. To check that the system admits it does not know.
3. Not really. One question can change by chance. Run it again and add more questions.

</details>

## Done when

- [ ] `python check.py 4` passes on your `starter.py`.
- [ ] You have a score for each chunk size and can say which is better.
- [ ] Your answer score is in `PROGRESS.md`. From now on, measure again after every change.

# Week 3: embeddings and vector search

**Goal:** find text by meaning, and understand why a search sometimes fails.

## Ideas to understand

- **Embedding:** a model turns text into a list of numbers. Texts with similar meaning get similar numbers.
- **Cosine similarity:** compares the direction of two vectors. Closer to 1 means more alike. Use it to rank results, not as a percentage of correctness.
- **Chunk:** a piece of a document. Too large mixes topics, too small loses context.
- **Overlap:** repeats a little text so that a sentence cut in half still appears whole somewhere.
- **Vector database:** stores vectors and finds the closest ones quickly. Yours checks every item, which is fine for hundreds but slow for millions.

## Sessions

1. **TODO 1.** Write `chunk_text()`. Print the chunks of `fees.md` and read them.
2. **TODO 2 and 3.** Write `cosine()` and `build_index()`.
3. **TODO 4.** Write `search()`, then run it on the 10 questions.
4. **Investigate.** Pick two poor results. Was the chunk too big, or the question too vague? Fix one. Then run `python -m week03_embeddings.with_qdrant` and compare.

## Go further

- Add a document of your own to `data/policies` and search it.
- Set `EMBEDDING_PROVIDER=hash` in `.env` and run the questions again. It only matches words, so you can see what a real embedding model adds. Change it back afterwards.

## Quiz

1. "Can my cousin sleep over?" shares almost no words with the policy. Why can it still match?
2. What goes wrong when a whole document is one chunk?
3. You change the embedding model. Can you keep the stored vectors?

<details><summary>Answers</summary>

1. Embeddings compare meaning, not exact words.
2. Its vector blends every topic, and search has nothing smaller to choose from.
3. No. Different models produce vectors that cannot be compared, so embed everything again.

</details>

## Done when

- [ ] `python check.py 3` passes on your `starter.py`.
- [ ] You can explain two bad results and have fixed one.
- [ ] You have written this week's notes in `PROGRESS.md`.

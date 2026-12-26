# Week 8: ship it

**Goal:** a project that someone else can open, run and trust.

## Ideas to understand

- **Docker image:** your app with Python and every package inside, so it runs the same everywhere.
- **Environment variables:** keys are given to the container when it starts. They are never inside the image or the code.
- **CI (continuous integration):** GitHub runs your tests on every push.
- **Smoke test:** a quick check that the running app does the basics.

## Sessions

1. **Docker.** Install Docker Desktop. Read the `Dockerfile` and explain each line to yourself. Then run these in the main folder:

   ```
   docker build -t college-assistant .
   docker run --rm -p 8000:8000 --env-file .env college-assistant
   ```

   In a second `start.bat` window: `python -m week08_ship_it.smoke --ask`

2. **GitHub and CI.** Create a private repository. Before the first commit, run `git status` and make sure `.env` is not listed. Push, then open the Actions tab and see the tests pass.
3. **Put it online.** Choose a host that runs Docker images and gives you HTTPS. In its settings add your API key, a new `JWT_SECRET` and your own `DEMO_PASSWORD`. Set a spending limit with your LLM provider first. Then run the smoke test with your web address.
4. **Tell the story.** Fill in `README_TEMPLATE.md` as your project's README and record a two-minute demo.

The data resets when the container is replaced. That is fine for a demo. Real use would need a hosted database.

## Quiz

1. Why must `.env` never be copied into the image?
2. The tests pass on your computer and fail in CI. What is a likely cause?
3. What stops a stranger from spending your LLM money?

<details><summary>Answers</summary>

1. Anyone who gets the image can read it.
2. Something exists only on your computer, such as a file, a setting or a package missing from `requirements.txt`.
3. The login, the limit on questions per minute, and the provider's spending limit.

</details>

## Done when

- [ ] The smoke test passes on your online address with `--ask`.
- [ ] GitHub shows a green check on your latest commit.
- [ ] A friend has run the project using only your README.
- [ ] You can explain the whole project in two minutes.

## After week 8

Pick one: use documents from your own work, add streaming replies, or build a second project from a blank folder. Building without a guide is the best proof that you have learned this.

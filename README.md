# eyeD3-test

Testing the [eyeD3 package](https://pypi.org/project/eyeD3/) to extract the chapter data from an MP3s ID3 tags.


## OUTPUT

Here's some sample output from a recent Cal Newport podcast w/ chapters:

```sh
% uv run main.py

[2:10] Deep Dive: Metrics 101
[24:45] How should I navigate the “grey area” when deciding to make a career change?
[27:36] Do you have a framework for young people to develop deep critical thinking?
[32:34] What should a father of 4 kids do for his next career move?
[35:36] Can skills from a high-pressure call center carry over to a career in cybersecurity?
[38:36] Should I have anticipated that my job was going to end?
[43:14] CALL: Returning back to work after a summer break
[46:47] CASE STUDY: Pursuing a hobby while combating digital doldrums
[55:52] WHAT I’M (NOT) READING: Vibe Reporting on AI
```

And some example output from a recent RealPython podcast episode w/ chapters containing links:
```sh
% uv run main.py

[0:00] Introduction <https://realpython.com/podcasts/rpp/264/>
[3:00] Recent conferences and talks <https://ep2025.europython.eu/>
[4:18] What's going on with LLMs?
[6:06] What happened with GPT-5 release? <https://garymarcus.substack.com/p/gpt-5-overdue-overhyped-and-underwhelming>
[8:14] Simon Willison - 2025 in LLMs so far <https://www.youtube.com/watch?v=YpY83-kA7Bo>
[9:00] How did we get here? <https://research.google/pubs/attention-is-all-you-need/>
[10:37] OpenAI's and scaling laws <https://openai.com/index/scaling-laws-for-neural-language-models/>
[12:25] Pivoting to post training
[16:01] Some history of AI eras
[17:54] Issues with measuring performance and benchmarks <https://www.evidentlyai.com/llm-guide/llm-benchmarks#reasoning-and-language-understanding-benchmarks>
[22:19] Chatbot Arena
[24:06] Languages are finite
[26:22] LLMs and the illusion of humanity - talk  <https://www.youtube.com/watch?v=kqJ7rZHFx84>
...
```

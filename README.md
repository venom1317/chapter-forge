# chapter-forge

Convert a total runtime in seconds followed by timestamped titles to an FFmetadata chapter file. Use MM:SS or HH:MM:SS and start at zero. Save the decoded ffmetadata field as UTF-8. The next start determines each end.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
100
00:00 Opening
00:12 Why it matters
01:10 Q&A
~~~

### Expected JSON

~~~json
{
  "ffmetadata": ";FFMETADATA1\n[CHAPTER]\nTIMEBASE=1/1\nSTART=0\nEND=12\ntitle=Opening\n[CHAPTER]\nTIMEBASE=1/1\nSTART=12\nEND=70\ntitle=Why it matters\n[CHAPTER]\nTIMEBASE=1/1\nSTART=70\nEND=100\ntitle=Q&A\n"
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.

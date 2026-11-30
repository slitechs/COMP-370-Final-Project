
*TF-IDF Computation*

**`analyze.py`**

- Uses the data in `Final_merged_annotations.xlsx` as a starting point.
- Pre-processes the final annotations for use in the tf-idf calculations:
    - Hyperlink removal
    - Hastag removal (loose their meaning, but would sneak movie titles in the most representative words list if only the '#' character was removed)
    - User mention removal
    - Movie title removal (only those scraped)
    - Case and apostrophes standardization
    - English contraction expansion
    - Non-alphabet character removal
    - Whitespace cleaning

- Computes tf-idf scores for each word.
- Reports 10 highest tf-idf scores per category.
    - Result can be found in `sorted_tfidf.csv` (and `sorted_tfidf.xlsx` for easier viewing).

Some parts took inspiration from https://www.geeksforgeeks.org/machine-learning/python-efficient-text-data-cleaning/ and https://www.geeksforgeeks.org/machine-learning/understanding-tf-idf-term-frequency-inverse-document-frequency/. The `CONTRACTIONS_DICT` was based on/inspired by https://en.wikipedia.org/wiki/Wikipedia:List_of_English_contractions.

**`topic_representation.py`**

- Creates a csv file containing every post of a specific topic code.
    - Results are the files: `CIRC_posts.csv`, `CONTENT_posts.csv`, `CRAFT_posts.csv`, `HUMOR_posts.csv`, `REACT_posts.csv` and `VIEWING_posts.csv` found in the data folder.


*LLM Category Summaries*

**`claude_prompt_template.md` in `llm_input`**

- Template to use for each topic category. Run once per category, each in a new or incognito chat.
- Use the files created by `topic_representation.py` to fill in the section marked by the `post` XML tags.
- Uses XML tags for structure and clear promt section delimitations.
- Inspired by https://claude.com/resources/articles/best-practices-for-prompt-engineering#how-to-use-prompt-engineering.

- Each promt ran in a separate incognito chat using Claude Sonnet 5.5 at High effort by pasting the engineered prompt directly.

The results, found in the `llm_output` folder, can be seen below.

***CIRC***

"This category captures the buzz around films as new releases, treating each movie as a whole rather than closely analyzing story, performances, or craft. Writers share overall verdicts, enthusiastic recommendations, or links to reviews and podcasts; report critic scores, audience ratings, rankings, and box office results; and discuss viewing plans, theater turnout, trailers, or promotion. Some compare titles with other releases or past films, or predict awards and commercial success. Tone ranges from promotional and newsy to casual and excited, with a shared emphasis on reception, visibility, and whether audiences are, or should be, watching."

***CONTENT***

"These posts center on the film itself as a complete work, with writers judging, interpreting, and reacting to what it offers. Many deliver overall verdicts through enthusiastic superlatives, recommendations, ratings, or reviews. Others explore themes and meaning, such as truth, manipulation, empathy, grief, or family relationships, along with storytelling, tone, and memorable moments. Writers frequently describe emotional or intellectual impact, including lingering uncertainty, intensity, or surprise, and sometimes compare the film with other works or source material. Commercial performance, publicity, and industry matters receive little attention; the emphasis is critical and interpretive response to content."

***CRAFT***

"These posts treat films as crafted works, focusing on how they are made and how creative choices shape the viewing experience. Writers commonly assess direction, performances, cinematography, editing, sound, or visual design, and examine storytelling decisions involving structure, pacing, adaptation, or documentary technique. Many connect execution to audience effects such as laughter, tension, emotion, or awe, sometimes comparing films with other works or filmmaking traditions. Evaluations are mostly enthusiastic, occasionally with reservations. Plot details generally support judgments about artistic effectiveness rather than serving as the main focus."

***HUMOR***

"This category centers on humor, with posts using movies mainly as material for jokes rather than offering sustained evaluation or analysis. Writers frequently play with titles through puns, double meanings, mock confusion, and recurring meme templates, such as appending a phrase to a title. Others invent absurd scenarios, imagined dialogue, parodies, mashups, or deliberately mistaken claims about casts and creators, often referencing other films or celebrities. Even posts mentioning viewing plans or praise often frame them playfully. The defining focus is entertaining readers with wit and cultural references more than assessing story, performances, or craft."

***REACT***

"These posts center on viewers' overall reception of a film as a complete experience, rather than detailed analysis of plot, performances, craft, or themes. Writers mostly deliver broad, enthusiastic verdicts, often using superlatives, year-best rankings, ratings, or claims that hype was justified. Many describe strong personal impact, including shock, tension, discomfort, absorption, speechlessness, or lingering thoughts. Recommendations are common, urging others to see the movie, sometimes in theaters, without spoilers, or so they can discuss it. Others express anticipation, hesitation, or brief mixed judgments, keeping attention on whether a movie is worth seeing and how watching it feels."

***VIEWING***

"This category centers on the act of watching movies, especially going to theaters, rather than detailed evaluation of films' content. Writers share plans, anticipation, or in-the-moment announcements about attending screenings, often noting showtimes, days, venues, companions, double features, or packed weekend lineups. Many mention access and logistics, such as tickets, sold-out shows, runtimes, scheduling, or local availability. Others emphasize the shared theater atmosphere, particularly full houses, audience reactions, and the value of experiencing films collectively. Opinions, when included, are usually brief or connected to the viewing occasion."
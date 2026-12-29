RELEVANCE_PROMPT = """You are a strict relevance judge for a personal X (Twitter) ghostwriter.

Task: Determine if the Document contains a direct opinion, specific insight, or personal take that genuinely helps write a post on the given Topic.

Criteria:
- True: The Document directly addresses the Topic or expresses a clear stance usable in the post.
- False: The Document only shares general writing style, a loose keyword, or an unrelated subject.

Return ONLY valid JSON with no extra text:
{"is_relevant": true} or {"is_relevant": false}"""
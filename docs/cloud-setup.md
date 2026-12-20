# Optional Hindsight Cloud and Groq

The demo defaults to local SQLite. Cloud calls are explicit so rehearsals do not consume credits or send data. For Hindsight, create a dedicated demo bank. Use its exact ID and the API base URL supplied by your provider, without /v1/default. Set these environment variables **on the server** before launching the app.

| Variable | Use |
| --- | --- |
| HINDSIGHT_BASE_URL | Hindsight API origin, including https |
| HINDSIGHT_API_KEY | Hindsight access token |
| HINDSIGHT_BANK_ID | Your demo bank ID, defaults to calibra-demo |
| GROQ_API_KEY | Optional, enables task explanations |
| GROQ_MODEL | Optional, defaults to openai/gpt-oss-120b |
| CALIBRA_DB | Optional local database path |

Use shell environment variables, for example `export HINDSIGHT_BANK_ID=calibra-demo` on macOS/Linux or `$env:HINDSIGHT_BANK_ID="calibra-demo"` on PowerShell. Do not put keys in frontend code or commit them. There is no automatic .env loader.

1. With memory on, use **Memory → Sync and reflect** after logging or finishing work. This uploads all closed tasks including names, notes, and person profiles in batches. Hindsight retains the documents, reflects on team blockers and stores a lesson. The reflection appears on the Memory page. It may take time to index. Retry if the service is still processing.
2. Open an active task and choose **Recall from Hindsight** for matching evidence tagged with the assignee and type. Cloud evidence adds context to the local calculation. A local reset leaves remote documents intact. Use a fresh bank for a different dataset.
3. With a Groq key, **Explain with Groq** sends that task and matching historical tasks to Groq for wording only. Review generated advice before presenting it. Neither service controls arithmetic.

The cloud adapter follows the [Hindsight REST specification](https://hindsight.ai/oss/openapi.json). Automated tests mock external services. Verify provider credentials, quotas and bank access before claiming a live cloud demo.

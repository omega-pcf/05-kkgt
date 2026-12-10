# DEP-002 — `POST /v2/account/articles` answers `400 {"message": " is missing"}` for a valid body, against the documented error table

**Reported to:** Figshare support (support@figshare.com / info.figshare.com)
**Reported by:** [contact email]
**Date:** 2026-12-09
**Endpoint:** `POST https://api.figshare.com/v2/account/articles`
**Auth:** personal token (created at figshare.com → Applications), used identically on every call below
**Status:** reproducible; minimum body `{"title": "x"}` fails, sibling create endpoints succeed with the same token

## Summary

Creating a private article through the API returns HTTP 400 with
`{"message": " is missing", "code": "BadRequest"}`. The message shape is that of a
*missing field* error (which your documentation assigns to **422**), but it arrives as a
**400**, which your documentation reserves for unparsable JSON. The same token, the same
JSON encoding, and the same request headers successfully create collections and projects,
and read/search articles — the failure is specific to the article-create endpoint.

## Reproduction (minimum)

```bash
curl -sS -i -X POST 'https://api.figshare.com/v2/account/articles' \
  -H 'Authorization: token YOUR_PERSONAL_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"title": "x"}'
```

Actual response:

```
HTTP/2 400
{"message": " is missing", "code": "BadRequest"}
```

Note the message contains an **empty field name** (`" is missing"`, leading space).

## What the official documentation says

1. **Error table** — `docs.figshare.com/v2/` § Errors (fetched 2026-12-09):

   > **400 Bad request** — Sending a body that cannot be parsed as JSON will result in this error response.
   >
   > **422 Unprocessable Entity** — Sending an invalid data structure in the body will trigger this error.
   > Invalid data can be any of the following: **missing field**; invalid value for a field; any other rules specific to an endpoint.

   The request body above parses as JSON, so per the table it should not be a 400; and a
   missing field should be 422, not 400.

2. **Swagger** (`api.figshare.com/v2/docs` → `ArticleCreate`): `required: ["title"]` — the
   minimum body satisfies it; no hidden required field is documented.

3. **Official upload example** — `docs.figshare.com` → *Example Upload on figshare*:

   ```python
   def create_article(title):
       data = {
           'title': title
           # You may add any other information about the article here as you wish.
       }
       result = issue_request('POST', 'account/articles', data)
   ```

   i.e. the documented example performs exactly the failing call.

## Test matrix (all against the same token, same day)

| # | Body / variation | Result |
|---|---|---|
| 1 | `{"title": "x"}` (documented minimum) | `400 {"message": " is missing"}` |
| 2 | + `"defined_type": "preprint"` | 400, same message |
| 3 | + `"defined_type": "dataset"` | 400, same message |
| 4 | + `"citation": "..."` | 400, same message |
| 5 | Full real deposit payload (title, description, defined_type, tags, authors, citation, license) | 400, same message |
| 6 | `Content-Type: application/json; charset=utf-8` | 400, same message |
| 7 | No `Content-Type` header | 400, same message |
| 8 | Malformed JSON (unparseable) | `400 {"message": "Request body validation error"}` — *different* message |
| 9 | Empty body | `400 {"message": "Missing required request body"}` — *different* message |

Rows 8 and 9 show the endpoint distinguishes its own 400 cases — the `" is missing"`
message is a third, distinct path.

## Discriminators (same token, same moment)

| Call | Result |
|---|---|
| `GET /v2/account/articles` | **200** — account and token valid; article listing works |
| `POST /v2/account/articles/search` with a JSON body | **200** — JSON encoding and auth fine |
| `POST /v2/account/collections` `{"title": "probe"}` | **201** (created, then deleted: `DELETE … → 204`) |
| `POST /v2/account/projects` `{"title": "probe"}` | **201** (created, then deleted: `DELETE … → 204`) |

Only `POST /v2/account/articles` fails; every other create/read path with the same
credentials succeeds.

## Expected behaviour

Per the error table and the upload example: `201 Created` with the created article
(`{"title": "x"}` is the documented minimum), or — if something is genuinely missing —
`422` naming the field.

## Environment

- API base: `https://api.figshare.com/v2`
- Personal token on a personal (non-institutional) account
- Client: plain `curl`/`urllib` (no SDK), JSON bodies, HTTP/2
- Reproduced on 2026-12-09 between ~21:00 and ~23:30 UTC-6

Please advise whether this is a known regression on the article-create validator, or
whether a field not present in the published `ArticleCreate` schema is required for
personal accounts.

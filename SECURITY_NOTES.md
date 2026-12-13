# SECURITY_NOTES.md — Recipe Box API Baseline Audit

## Summary
Tested `recipe-box-api` locally on `http://127.0.0.1:5000` with no authentication headers, tokens, or cookies. Every CRUD operation succeeded anonymously, confirming the API is functional but unprotected.

## Observed Exposure (Anonymous Caller)
- **READ (`GET /recipes`, `GET /recipes/1`, `GET /recipes/3`)**: Returned all stored recipes, including recipe `3` (`"Secret family hot sauce"`) despite `"is_public": false`.
- **CREATE (`POST /recipes`)**: Persisted a new record directly into `recipes.db` with no identity check.
- **UPDATE (`PUT`/`PATCH /recipes/<id>`)**: Overwrote an existing recipe without verifying identity or ownership.
- **DELETE (`DELETE /recipes/<id>`)**: Permanently deleted the record (confirmed via follow-up `404`).

## Key Takeaways
1. **Functionality != Security**: Successful `2xx` responses prove routes and database queries work, not that the caller is authorized.
2. **Obscurity Is Not Protection**: Sequential IDs (`/recipes/3`) and un-enforced `is_public` flags do not protect private data.
3. **Next Steps**: Enforce authentication (`401 Unauthorized` for anonymous protected requests) and ownership/authorization checks (`403 Forbidden` for unauthorized edits/deletes).

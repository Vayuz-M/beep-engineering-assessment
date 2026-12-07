1. Experience parsing used the last number in a range, excluding fresher-eligible roles.
2. Changed parsing to use the first (minimum) numeric requirement.
3. City normalization now trims whitespace and ignores case.
4. Duplicate detection now compares normalized company/title/city values.
5. Added search() with city, title-substring, and fresher filters.
6. Added a FastAPI GET /jobs endpoint with JSON results.
7. Results are deduplicated and sorted by posting date, newest first.
8. Kept supplied tests unchanged and added focused search coverage.
9. Chose the backend track; no frontend page or deployment was built.

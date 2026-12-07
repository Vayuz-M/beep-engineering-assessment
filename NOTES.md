1. Fixed city normalization so aliases and mixed casing resolve consistently.
2. Fixed experience parsing to use the minimum value in ranges such as 0-2 and 1-3 years.
3. Made duplicate detection case-insensitive across company, title, and normalized city.
4. Added the required search(jobs, city, role_contains, fresher_only) function.
5. Added GET /jobs with city, title query, and fresher_only filters; results sort newest first.
6. Preserved all 325 supplied job records; stored the dataset compactly and decode it transparently in load().
7. Kept the original assessment tests unchanged and added separate tests for search behavior.
8. Chose the backend track; no frontend page or deployment was built.

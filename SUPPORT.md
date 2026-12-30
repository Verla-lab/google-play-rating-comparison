# Troubleshooting

Python 3.12, no packages. Use fresh output directories. Both listing files must be nonempty JSON arrays, each at most 2 MB, with at most 5000 combined rows. Use only completed listings after checking the upstream result and permissions; the confirmation flag cannot detect a truncated array. Any challenge or denied access means stop. Partial, mixed-market, conflicting duplicate or invalid normalized rows stop the run. Use the exact example schema, not review exports. Confirm a consistent capture window and device class. Do not convert absent apps or null ratings to zero.

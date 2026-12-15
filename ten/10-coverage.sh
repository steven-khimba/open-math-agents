#!/bin/zsh
# Structural coverage audit; aggregate replay separately validates digests.
set -euo pipefail

checkpoint_dir="${1:-.cache_hargrave/h2-charge/deep-cap13}"
limit="${2:-82478}"

find "$checkpoint_dir" -maxdepth 1 -type f -name '*.json' -exec basename {} \; |
  awk -F- -v limit="$limit" '
    $1 !~ /^[0-9]+$/ || $2 !~ /^[0-9]+$/ { invalid = 1; next }
    { print $1, $2 }
  ' | sort -n | awk -v limit="$limit" '
    BEGIN { cur = 0; covered = 0; gaps = 0 }
    {
      if ($1 < 0 || $2 <= $1 || $2 > limit) {
        printf "invalid interval [%s,%s)\n", $1, $2
        invalid = 1
        next
      }
      if ($1 > cur) {
        printf "missing [%d,%d)\n", cur, $1
        gaps++
      }
      if ($2 > cur) {
        covered += $2 - (($1 > cur) ? $1 : cur)
        cur = $2
      }
    }
    END {
      if (cur < limit) {
        printf "missing [%d,%d)\n", cur, limit
        gaps++
      }
      printf "covered-prefixes=%d of %d; gaps=%d; interval-end=%d\n", covered, limit, gaps, cur
      exit (gaps || invalid || covered != limit) ? 1 : 0
    }
  '

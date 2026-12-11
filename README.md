# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/tqn-99/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/tqn-99/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Kompetisi: [Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) — $2, 1 dibayar (winner-take-all). Deadline: 13 Des 2026 02:25 WIB.

## Entry (132 karakter, 1 baris)

> Shipped 214 tests, migrated 11 databases. In progress: the deploy Dan broke at 3:12 a.m. Blocked: Dan, who keeps 'fixing' my config.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis baris di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, tepat 1 baris, ≤ 160 karakter. Output deterministik — teks yang sama di setiap run.

Tiga unsur standup lengkap (shipped / in progress / blocked) + metrik spesifik (214 tes, 11 database, jam 3:12 pagi) + orang bernama sebagai blocker (Dan) + punchline: blocker-nya manusia yang 'memperbaiki' config. Menghindari lelucon klise 'turn it off and on again' yang sudah jenuh di field.

Pemetaan kriteria juri: status standup asli dengan shipped/working/blocked (kriteria 1), sudut segar — blocker-nya manusia (kriteria 2), punchline yang mendarat (kriteria 3), metrik dan tugas spesifik (kriteria 4), 132 dari 160 karakter tanpa hashtag (kriteria 5).

## Tes

```bash
python3 main.py
# wrote 132 chars to /output/entry.txt
```

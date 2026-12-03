# Matchup 8: the NBA Cup semifinals

*3 Dec 2026. Adds to `20261203b-matchup8.md`, which counted only the games ESPN's schedule lists.*

## What counts

- **The semifinals count; the final does not.** The quarterfinals and semifinals are regular-season games. The final is an 83rd game outside the regular season, so its stats don't count ([NBA.com, Cup 101](https://www.nba.com/news/nba-cup-101); [inkl](https://www.inkl.com/news/does-the-nba-cup-final-game-count-toward-the-regular-season-here-s-the-answer)).
  - A team that reaches the final adds **one** counted game next week, not two.
  - The final is on Fri 11 Dec US, Sat 12 Dec 12:00 PM Melbourne, in Indianapolis ([ESPN](https://www.espn.com/nba/story/_/id/49577473/2026-nba-season-tournament-cup-format-highlights-updates)).
- **The semifinals are on Tue 8 and/or Wed 9 Dec US**, at the higher seed's home ([ESPN](https://www.espn.com/nba/story/_/id/49577473/2026-nba-season-tournament-cup-format-highlights-updates); [Fox Sports](https://www.foxsports.com/stories/nba/2026-nba-cup-schedule-group-play-knockout-rounds-championship)).
  - No other NBA games are scheduled on those days, so every semifinal player fills an open slot.
  - ESPN's schedule leaves them out until the teams are known. Before this report, `matchup.py` counted no games on those days.
- **The bracket:**
  - East: ATL–PHI winner vs DET–BOS winner.
  - West: DAL–SA winner vs POR–MEM winner.
  - Teams knocked out in the quarterfinals get no extra game.

## Who it touches

| Team | Quarterfinal (Melbourne) | Ours | Cream Abdul-Yammar's | Free agents in our plans |
|---|---|---|---|---|
| ATL | vs PHI, Sat 5 11:00 AM | — | Onyeka Okongwu (32.3) | — |
| PHI | @ATL, Sat 5 11:00 AM | Dominick Barlow (33.3, out Fri 4) | LeBron James (48.9) | — |
| DAL | vs SA, Sat 5 1:30 PM | — | — | — |
| SA | @DAL, Sat 5 1:30 PM | — | Victor Wembanyama (77.1) | — |
| DET | vs BOS, Sun 6 11:30 AM | Cade Cunningham (46.5) | — | Isaiah Joe |
| BOS | @DET, Sun 6 11:30 AM | Paul George (29.5) | — | — |
| POR | vs MEM, Sun 6 2:00 PM | — | — | Toumani Camara |
| MEM | @POR, Sun 6 2:00 PM | — | — | — |

Rates from `council/matchup.py`.

- **Cream gains more than we do.** One of LeBron or Okongwu plays a semifinal for certain, and Wembanyama plays one if San Antonio wins.
  - Their projection rises from 994 to between 1026 (ATL and DAL win) and 1120 (PHI and SA win).
- **We get one of George or Cunningham**, whichever team wins Detroit–Boston, as long as both are still on our roster.
- **All four quarterfinals end before this week's last lock.** POR–MEM finishes around Sun 6 4:30 PM Melbourne, and the last pre-load deadline is **Mon 7 7:30 AM**. Every pre-load can wait for its result.

## The pre-loads by quarterfinal result

**Command:** `python council/matchup.py --next --min-minutes 16 --swap ... --preload --game <AWAY@HOME:DATE> ...`.

- `--game` is new. It adds a game ESPN's schedule doesn't list yet, with tip-off taken as 7:00 PM ET.
- East semifinal on Tue 8, West on Wed 9. Both days are empty, so the date doesn't change the values.
- The other two semifinalists were set to PHI and SA. They move only Cream's total.
- *Keep* is next week's total with no next-week adds. It compares the pre-loads like for like.
- You already moved Duren to IR and Kawhi to the bench (ESPN sync, 3 Dec).

| This week's adds | No semifinals (ESPN today) | BOS + POR win | BOS + MEM win | DET + POR win | DET + MEM win |
|---|---:|---:|---:|---:|---:|
| **Barlow → Melton, George → Bassey** | **1296** | **1296** | **1296** | **1343** | **1343** |
| Barlow → Bassey, keep George | 1267 | **1296** | **1296** | 1313 | 1313 |
| Barlow → Camara (kept), George → Bassey | 1264 | 1291 | 1264 | 1338 | 1311 |
| Barlow → Green, George → Bassey | 1283 | 1283 | 1283 | 1329 | 1329 |
| Barlow → Camara (kept), keep George | 1226 | 1283 | 1256 | 1300 | 1273 |
| Barlow → Camara → Green, keep George (your plan) | 1245 | 1274 | 1274 | 1291 | 1291 |

- **The DET columns assume Cunningham is back for the semifinal.** He has right knee tendinopathy: no timetable reported ([NBC Sports, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/cade-cunningham-knee-out-again-wednesday)); *ESPN est. 5 Dec*. If he misses it, every DET figure drops by his rate, 46.5.
- **Isaiah Joe** (DET) leads the DET columns as a pre-load: 1357 with George → Bassey. That figure counts Joe's starter rate and Cunningham's semifinal together. Cunningham's return ends Joe's start, so the run overstates it.
- **Keeping Barlow if PHI wins** adds 8 (1350 against 1343 with DET, 1304 against 1296 with BOS), and only if his back holds.
  - He has had a lumbar stress reaction. He was ruled out of Wed 2 vs DEN and of Fri 4 @ATL ([FantasyPros](https://www.fantasypros.com/nba/news/624098/dominick-barlow-back-ruled-out-wednesday.php); [FanDuel](https://www.fanduel.com/research/nba/player-news/injuries/dominick-barlow-out-december-4-2026-against-hawks-back)). No timetable reported; *ESPN est. 4 Dec*.
  - Drop him whatever PHI does.

## What changes

**Your plan holds up better with the semifinals counted.** Take Camara now, then make the last add after the quarterfinals. Every Detroit–Boston and Portland–Memphis result is known before it.

- **The last add is Bassey, not Green, in every outcome.** Green trails by 22 in each column: 1274 against 1296 if BOS wins, and 1291 against 1313 if DET wins.
- **Against the two pre-loads without Camara** (Barlow → Melton, George → Bassey), your plan loses nothing if BOS wins. It loses 5 if DET and POR win, and 30 if DET and MEM win.
  - Camara adds 54 this week, but this week is projected lost by 203 even with him.

| Result | Last add, Sun 6 (by Mon 7 7:30 AM Melbourne) | Next week, no adds |
|---|---|---:|
| **BOS beats DET** | Drop Camara after his game vs MEM → add Bassey. Keep George: he plays the semifinal and Sun 13. | 1296 |
| **DET beats BOS, POR beats MEM** | Keep Camara: he plays the semifinal and Sat 12. Drop George after his game @DET → add Bassey. | 1338 |
| **DET beats BOS, MEM beats POR** | Drop Camara after his game vs MEM → add Bassey. Keep George. | 1313 |
| ATL or PHI, DAL or SA | Changes nothing for us. Cream's total moves from 1026 to 1120. | — |

- **DET and MEM:** keeping Camara and dropping George for Bassey scores 1311, within 2 of the pick. Both players have one game next week. Keep George: season 38.2 (18), ESPN projection 38.5, against Camara's season 24.9 (21) and projection 23.8.

### Calendar (this week)

The deadline is each day's first NBA tip-off (Melbourne). Lineup and Final are this week's (`20261203-matchup7.md`). Golden State and New Orleans don't play on Sun 6, so the Sun 6 adds score nothing this week.

| Plan | Thu 3 · adds by Fri 4 11:30 AM | Fri 4 · by Sat 5 11:00 AM | Sat 5 · by Sun 6 11:30 AM | Sun 6 · by Mon 7 7:30 AM | Lineup | Final | Next week, no adds |
|---|---|---|---|---|---:|---|---:|
| **Your plan, BOS wins** | Drop Barlow now (ruled out for his only game, @ATL) → add Camara | — | — | Drop Camara after his game vs MEM → add Bassey | 374 | about 911–1114 | 1296 |
| **Your plan, DET and POR win** | Drop Barlow now (ruled out for his only game, @ATL) → add Camara | — | — | Drop George after his game @DET → add Bassey | 374 | about 911–1114 | 1338 |
| **Your plan, DET and MEM win** | Drop Barlow now (ruled out for his only game, @ATL) → add Camara | — | — | Drop Camara after his game vs MEM → add Bassey | 374 | about 911–1114 | 1313 |
| Your plan as written (Green) | Drop Barlow now (ruled out for his only game, @ATL) → add Camara | — | — | Drop Camara after his game vs MEM → add Green | 374 | about 911–1114 | 1274 (BOS) / 1291 (DET) |
| No Camara | — | — | — | Drop Barlow now (ruled out for his only game, @ATL) → add Melton; drop George after his game @DET → add Bassey | 320 | about 857–1114 | 1296 (BOS) / 1343 (DET) |

### Steps

1. Drop **Dominick Barlow** now (no game left this week), then add **Toumani Camara** before **Fri 4 11:30 AM**.
2. Wait for **BOS @DET** (tips Sun 6 11:30 AM Melbourne) and **MEM @POR** (tips Sun 6 2:00 PM Melbourne).
3. Make the last add before **Mon 7 7:30 AM**, from the table above:
   - **BOS wins:** drop **Camara** after his game against **MEM**, then add **Charles Bassey**.
   - **DET and POR win:** drop **Paul George** after his game against **DET**, then add **Bassey**.
   - **DET and MEM win:** drop **Camara** after his game against **MEM**, then add **Bassey**.

### Players

- **Toumani Camara** (POR): season 24.9 (21), L7 30.8 (4), L15 26.4 (8), L30 23.0 (16), ESPN projection 23.8, rate 27.1.
  - His L7 is 5.9 over his season because of one game: 37 min and six threes on 1 Dec. He has started all 21 games.
- **Charles Bassey** (GS): season 23.8 (19), L7 26.0 (4), L15 31.6 (7), L30 27.1 (14), ESPN projection 14.5, rate 26.9, role rate 33.6 ‡. He is the starting center, through 13 Dec.
- **Paul George** (BOS): season 38.2 (18), L7 19.7 (3), L15 31.8 (6), L30 35.1 (12), ESPN projection 38.5, rate 29.5.
  - His L7 is 18.5 under his season because of poor shooting in two of his three games. His minutes are steady at 29.3.
- **Jalen Green** (NO): season 22.2 (20), L7 19.5 (4), L15 25.6 (7), L30 23.4 (16), ESPN projection 32.4, rate 22.8.
  - Illness: day-to-day, no timetable reported, *ESPN est. 7 Dec*.
  - The trade wasn't official on 3 Dec ([AP](https://wsbtv.com/sports/suns-acquire-veteran/UFHNVE6OXY5U5K7T7JCLBU6L6I)).

## Next week: the semifinal days are for streaming

**This is a what-if.** It takes BOS and POR as winners, with the two pre-loads without Camara, and rotates their slots: `--rotate "De'Anthony Melton@2026-12-07" "Charles Bassey@2026-12-07"`.

- Keeping both scores 1296.
- **With 4 adds the best plan is +121.8**:
  - Tue 8: Melton → Neemias Queta (BOS)
  - Wed 9: Queta → Toumani Camara (POR)
  - Sun 13: Camara → Derik Queen (NO); Bassey → Isaiah Joe (DET)
- Each semifinal streamer fills a day on which nobody else plays.
- **The add limit should rise.** `matchup.py` counts one add per game day, which matches the limit ESPN sets. Next week has 4 game days today. When ESPN lists the semifinals, it should have 5 if both are on one day, or 6 if they are on two days.
  - Read the limit from `matchup.py --next` (the **Adds** line) once ESPN lists them.
- **Re-run on Sun 6 evening** with the real semifinalists: `--game AWAY@HOME:YYYY-MM-DD`, or no `--game` once ESPN has the games.
- **Tip-off times are not set.** The run takes 7:00 PM ET, which makes the add deadline Wed 9 11:00 AM Melbourne for a Tue 8 semifinal. Use the real first tip-off once it is published.

## Sources

- [NBA.com: Emirates NBA Cup 101](https://www.nba.com/news/nba-cup-101)
- [inkl: Does the NBA Cup final count toward the regular season?](https://www.inkl.com/news/does-the-nba-cup-final-game-count-toward-the-regular-season-here-s-the-answer)
- [ESPN: 2026 NBA Cup schedule, scores, quarterfinal matchups](https://www.espn.com/nba/story/_/id/49577473/2026-nba-season-tournament-cup-format-highlights-updates)
- [Fox Sports: 2026 NBA Cup schedule](https://www.foxsports.com/stories/nba/2026-nba-cup-schedule-group-play-knockout-rounds-championship)
- [NBC Sports: Cade Cunningham out again Wednesday, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/cade-cunningham-knee-out-again-wednesday)
- [FantasyPros: Dominick Barlow ruled out Wednesday](https://www.fantasypros.com/nba/news/624098/dominick-barlow-back-ruled-out-wednesday.php)
- [AP: Suns acquire Murray, 3 Dec](https://wsbtv.com/sports/suns-acquire-veteran/UFHNVE6OXY5U5K7T7JCLBU6L6I)
- [FanDuel: Dominick Barlow out Fri 4 Dec @ATL](https://www.fanduel.com/research/nba/player-news/injuries/dominick-barlow-out-december-4-2026-against-hawks-back)

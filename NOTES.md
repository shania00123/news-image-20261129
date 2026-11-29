# Notes — Sunday 29 November 2026

## Counted stories (23)

All stories below happened or were first reported on Sunday
29 November 2026. Claims are labelled as claims; preliminary results
are marked preliminary.

### Lead

1. Russia–Ukraine overnight strikes: at least 4 dead, 20+ wounded
   across Ukraine and Russia; Odesa 1 dead; Zaporizhzhia mother
   killed, 14-year-old rescued; Kharkiv 9 wounded; Belgorod 1 dead,
   6 wounded. Source: AP / Al Jazeera.

### Diplomacy

2. Zelenskyy tells Al Jazeera Ukraine is ready for a ceasefire at the
   current contact line without formally recognising annexations.
   Source: Al Jazeera.
3. Netanyahu meets Eisenkot for about two hours on Sunday; Eisenkot
   plays down a unity government. Source: Reuters.
4. Eight nations jointly call for Palestinian elections in Q1 2027.
   Source: joint statement reported Sunday.

### Europe votes

5. Spain votes in a snap election: 350 deputies and 209 senators;
   housing and immigration are top issues. No winner or seat count
   claimed. Source: Sunday election reporting.
6. Swiss referendums, preliminary: easing arms exports ~55% yes;
   fireworks limits ~58% yes; VAT rise rejected ~56% no. Source:
   preliminary results reported Sunday.
7. Russia claims capture of Kolomiytsi village, Dnipropetrovsk.
   Labelled as a Russian claim, not verified. Source: Russian claim
   reported Sunday.

### Middle East

8. Gaza: 2 Palestinians killed Sunday in Jabaliya-area strikes.
   Source: Anadolu / WAFA (AP reported 1 early Sunday; the later
   Sunday toll of 2 is used).
9. IRGC says two oil tankers, including a supertanker, hit mines and
   burned on an unauthorised Hormuz route. Labelled as a claim; AP
   notes it is not independently verified. Source: IRGC via AP.
10. Saudi-led coalition says it carried out a military response after
    calling for evacuation of Ras Isa port; a Houthi ballistic
    missile toward Riyadh was intercepted. Source: coalition
    statement reported Sunday.
11. Pakistan says Sunday it is sending troops to Saudi Arabia.
    Source: Pakistani statement reported Sunday.

### Asia-Pacific

12. Philippine Coast Guard accuses China of illegal marine research
    in the Philippine EEZ off Ilocos Norte (Sunday accusation; the
    vessel entered the EEZ on 26 Nov, which is not dated as Sunday).
    Source: Philippine Coast Guard.
13. South Korea President Lee Jae Myung says a North Korea–China
    summit is hard to predict. Source: Sunday reporting.
14. NZ PM Christopher Luxon holds constructive talks with the
    Opportunity Party; National 40, ACT 13, NZ First 12,
    Opportunity 7. Source: Sunday reporting.
15. China warns Sunday that Taiwan reunification cannot be stopped
    (framed only as a Sunday statement; Taiwan's local elections
    were held Saturday and are held out below). Source: Chinese
    statement reported Sunday.
16. VP Sara Duterte's lawyer says she will testify Friday in the
    impeachment trial (Sunday statement). Source: lawyer's statement
    reported Sunday.

### Americas & Africa

17. Macy's 100th Thanksgiving parade held Sunday after postponement.
    Source: Sunday event reporting.
18. El Niño floods reported Sunday in Peru and Ecuador; Ecuador at
    least 34 dead since late August (not Sunday deaths). Source:
    Sunday flood reporting.
19. Nigeria signals a major halal-economy role and livestock ties
    with Türkiye. Source: Sunday reporting.

### Sport Sunday

20. MotoGP Valencia: Raul Fernandez wins, Marc Marquez 2nd in his
    final race, Pedro Acosta 3rd. Source: Reuters.
21. Cricket NZ v India Day 3: India 246 (Dhruv Jurel 88), New
    Zealand 133/3 and lead by 243 (Devon Conway 51, Rachin Ravindra
    46*), Jasprit Bumrah 2-34. Source: Sunday score reporting.
22. England beat Australia by 7 runs in the 4th T20I and seal the
    series 3–1; Mitchell Marsh 119, Sam Curran 50*. Source: Sunday
    score reporting.
23. Everton 1–1 Liverpool. Source: Sunday result.

## DATE CHECK — held out (not Sunday news)

- Saturday 28 Nov: Taiwan local elections and nuclear referendum;
  Kunar explosion; Madama killing; Kremenchuk late Saturday.
- Earlier: Black Friday spending; F1 Qatar qualifying.
- Future / unverified: Dangote listing due 1 Dec; Davis Cup, F1 race
  and Chess Game 5 results unverified at build time; Spanish seat
  results not claimed.

## Design notes

- Masthead names the day in full: SUNDAY 29 NOVEMBER 2026.
- Front-page grid: lead band with night-skyline visual, three
  balanced columns (Diplomacy/Europe, Middle East/Asia-Pacific,
  Asia-Pacific/Americas & Africa), a Sport Sunday strip, and a DATE
  CHECK strip proving date purity.
- Type: headlines 27px condensed bold, sublines 19–20px, so the page
  stays readable when shrunk; no tiny footnotes.
- Claims carry claim labels (Kolomiytsi, Hormuz); Swiss figures are
  marked preliminary; no Spanish result is claimed.

## Verification

- `python3 render.py` run twice: poster.png sha256 identical
  (9134afaf11ac76c2261a75ea98988fde675fbbe2b7a486fd068fce61b26bdb8e).
- `main.py` run twice with MAKEFUN_OUTPUT_DIR: both entry.png outputs
  byte-identical to each other and to poster.png (cmp clean).
- poster.png: 1024x1024 PNG, 204047 bytes (<= 1 MiB).
- Visual inspection: no clipped or overflowing text; date, lead
  story, all 23 counted stories and DATE CHECK strip legible.

# Autopilot runbook — @soulmatesigns.daily

Every scheduled run follows these steps exactly. Owner: Malkiat. He approved automatic publishing of
reels made by this system to @soulmatesigns.daily (max 2 per day), following the rules below.

## OWNER 8 Dec 2026 00:21 IST: "dont post caraosual post" — NO CAROUSELS AND NO PHOTO POSTS, ANYWHERE
From 8 Dec 2026 the CAROUSEL run and the PHOTO/AFTERNOON POST run publish NOTHING on Instagram or Facebook: log "carousel/photo off (owner 8 Dec)" and stop.
(They got 0–3 views each.) Reels (VPS browser tasks) and stories are unchanged. Only the owner can turn carousels/photos back on.

## IG REELS NOW POSTED FROM THE VPS BROWSER (owner 1 Dec 2026: "use vps")
From 1 Dec the daily Instagram REEL is uploaded through Meta Business Suite in the VPS Chrome (reels_composer, Post to = soulmatesigns.daily only)
together with the 20:30 IST Facebook reel task. So the autopilot REEL run (9:42 ET) must NOT post the reel to Instagram via the API
(that would double-post) — log "IG reel → VPS browser" and stop. Carousel / photo / story runs are unchanged.

## IG REEL FIRST — NO FALSE 24h PAUSE (owner 1 Dec 2026: "why are not posting reels on ig")
Found 1 Dec: every 11:42 ET photo run got 'Action is blocked' (code 4 / 2207051, 'Application request limit reached') from media_publish
BUT the photo WAS live each time — and the run still wrote a 24 h data/API_PAUSE_UNTIL, so the next morning's IG REEL (9:42 ET) was skipped
27, 28, 29, 30 Nov (last IG reel = 26 Nov). New rules, these override the pause lines below:
 a) If media_publish returns code 4 / 2207051 but the media id exists / the post is live → it is an APP rate-limit message, NOT an account block:
    log it, do NOT create data/API_PAUSE_UNTIL, do NOT retry publish (that would double-post).
 b) Only if the post did NOT go live: write API_PAUSE_UNTIL = now + 6 h (never 24 h), so the next day's 9:42 ET reel is never blocked.
 c) To cut API calls: never poll container status more than once every 30 s (max 10 polls), and skip the IG part of the PHOTO run (FB Page only)
    on any day the IG reel run already hit an error. The IG REEL is the priority post of the day.

## API PAUSE CHECK (every run, first): if data/API_PAUSE_UNTIL exists and its timestamp is in the future, publish NOTHING to INSTAGRAM (no IG API writes) and log "IG paused" to data/errors.log — but STILL publish the FACEBOOK Page part of the slot (carousel / photo post / story on the FB Page via graph.facebook.com), because the block is Instagram-only (owner 20 Nov 2026: "are u posting every thing" — FB must not stop when IG is blocked). Delete the file once the time has passed.

## Constants
- Instagram API: https://graph.facebook.com/v21.0  (the environment's network secret adds the token; never print or log tokens)
- IG user id: 17841459940404036
- Facebook Page: Soulmate Signs, https://www.facebook.com/profile.php?id=61596275964324 (created 2 Nov 2026; API page id 1402297082968632; app has pages_manage_posts/pages_read_engagement/pages_show_list; needs the regenerated token)
- Repo: newnagiajnala-dotcom/soulmatesigns-system (branch main). Public raw base:
  https://raw.githubusercontent.com/newnagiajnala-dotcom/soulmatesigns-system/main/
- Bio link (MAIN, since 7 Nov 2026 = sketch sales page): https://soulmatesigns.org/ (same page also at /sketch). Quiz moved to https://soulmatesigns.org/quiz/ (linked at the bottom of the sales page).  → hoplink affiliate=abhi10k
- Sales page for PROMO reels: https://soulmatesigns.org/sketch (headline matches promo reels; hoplink tid = ?src value + a/b, e.g. ?src=promo1 → tid promo1a).
  Promo reel captions say "Link in bio ✨". NO URLs in Facebook descriptions (7 Nov 2026 finding: the only FB reel without a link got 450 views; every reel with a link got 0-8 — Facebook buries reels with outside links). FB description = the Instagram caption with "Link in bio ✨" replaced by "Link on our Page ✨". The Page intro already links soulmatesigns.org.

## DAILY PLAN (owner confirmed 15 Nov 2026 22:56 IST: "1 reel, carousel and post") — OVERRIDES the run mapping below
Autopilot runs at 7:41, 9:41, 11:41, 13:41 US Eastern. Map by US Eastern start time:
- 07:00–08:59 = CAROUSEL run → "Daily chart carousel" section only (Instagram + Facebook).
- 09:00–10:59 = REEL run → ONE chart reel (Reel slots rules + TOP-20 RULE in step 7). Instagram only — the Facebook reel is uploaded natively by the 20:30 IST browser task.
- 11:00–12:59 = PHOTO POST run → "Daily chart photo post" section only (Instagram + Facebook).
- 13:00–15:59 = STORY run → "Daily story" section only.
- Any other time: do nothing, log "off-slot run".
Content = ONLY formats proven viral (owner 15 Nov: "copy from other pages, same viral reels, not new"): your month + their month pairs; love matches for <SIGN> part N (12-sign series); first initial = soulmate's initial; match your initials (soulmates or besties?); zodiac → soulmate's sign. Own design (reelgen/chart_reel.py look), never reupload anyone's video. Use the SAME chart topic for that day's carousel, reel and photo post (spec = the day's promo/chart/chartN.json; build the next one if none is unused — next sign in the "love matches" series first).
DAY TOPIC = data/calendar.json "days"[<today US Eastern>] (30-day calendar, owner 16 Nov). If the entry starts with TODO or the date is missing, build the next chart per the 'love matches' series / owner's calendar and add it to calendar.json.
Caps: 1 reel + 1 carousel + 1 photo post + 1 story per day per platform.

## INSTAGRAM CAROUSEL PAUSED (19 Nov 2026, safety): IG media_publish of the carousel returned "Action is blocked" (code 4 / 2207051) on BOTH 17 Nov and 19 Nov, each time freezing all API posting for 24 h (reel, photo post and story lost). Until the owner says otherwise: in the CAROUSEL run post the carousel to the FACEBOOK Page ONLY (feed with attached_media, caption ending "Comment YES"); do NOT create or publish any Instagram carousel container. IG still gets the reel, the photo post and the story.

## Daily chart carousel (ON again 15 Nov — chart look, not the old nebula listicle)
- Skip if posts/<today ET>/carousel_posted exists. Render: python3 reelgen/chart_carousel.py promo/chart/chartN.json posts/<date> → slide1..k.jpg, slideN_fb.jpg, slideN_ig.jpg, post_fb.jpg, post_ig.jpg. Commit + push; wait for raw URLs (200).
- Instagram: children = slide1..k + slideN_ig (is_carousel_item=true) → CAROUSEL container, caption = "<hook in one line> 👀 swipe to find yours 👉\nTag your person 💌 Follow for tomorrow's chart ✨\nCurious what your soulmate looks like? Link in bio ✨" + 4 hashtags → publish.
- Facebook (page token as in 7b, never print it): photos published=false for slide1..k + slideN_fb → POST /1402297082968632/feed message=<caption ending "💬 Comment YES and we'll message you the link 💌"> attached_media=[...]. NO URL in the FB caption. YES = owner's Comment-to-message keyword (works on feed posts, sends the link in Messenger).
- Write posts/<date>/carousel_posted with ids; performance.csv row (format "chart-carousel").

## Daily chart photo post (new 15 Nov)
- Skip if posts/<today ET>/photo_posted exists. Use posts/<date>/post_ig.jpg and post_fb.jpg (render with chart_carousel.py if missing).
- Instagram: IMAGE container image_url=<raw post_ig.jpg>, caption "<hook> 👀 find yours ⬇️\nScreenshot + send it to your person 💌\nCurious what your soulmate looks like? Link in bio ✨" → publish.
- Facebook: POST /1402297082968632/photos url=<raw post_fb.jpg> caption="<hook> 👀 find yours\n💬 Comment YES below and we'll send you the link in Messenger ✨" (no URL).
- Write posts/<date>/photo_posted; performance.csv row (format "chart-photo").

## Steps each run
00. Tool check (every run, 10 s): note whether Higgsfield MCP tools are available (try the Higgsfield balance tool). Append one line to data/errors.log:
    "<ISO time> tools: higgsfield=<yes|no> balance=<n|-> run=<morning|midday|afternoon|evening>".
0. Check the current US Eastern time. 12:00–15:59 = MIDDAY STORY run: follow only the "Daily story" section, then stop.
   16:00–18:59 = AFTERNOON POST run: follow only the "Daily carousel post" section, then stop.
1. `git pull`. Read playbook.md, data/performance.csv, research/top-reels.csv (skim), and the last 10 reels/*/spec.json.
2. Update stats: for every row in data/performance.csv posted in the last 30 days, GET
   `/{media_id}/insights?metric=views,reach,likes,comments,shares,saved,ig_reels_avg_watch_time` (fall back to `plays` if `views` errors;
   ig_reels_avg_watch_time is ms — append it as a note in data/retention.csv: date,reel_id,format,avg_watch_s,length_s — added 10 Nov for the 3-second retention fix)
   and write the numbers into that row. Also GET `/17841459940404036?fields=followers_count` and append
   `date,followers` to data/followers.csv.
   Facebook rows (reel_id "FB-<video_id>"): GET /<video_id>/video_insights?metric=blue_reels_play_count,post_impressions_unique (Page token; never print it)
   and write the play count into the views column (added 9 Nov — owner: "Facebook is dead", we had no FB numbers).
3. QUEUED FIRST: if any reels/NNN/spec.json has "queued": true, a post_on date ≤ today (US Eastern), matching slot, and no row in
   data/performance.csv for it, publish that reel (its reel.mp4 + spec caption) at step 7 instead of making a new one; then set queued to false.
   Otherwise decide what to make, using the weekly mix in playbook.md (count what was posted in the last 7 days and fill the
   biggest gap). From day 7 on, lean toward the format with the best views per reel over the last 14 days.
4. Write reels/NNN/spec.json (next number). Hook must be NEW (not used in any earlier spec). Rules:
   - F0 meme → template "split" (reelgen/split_reel.py): title, incoming, left{head,reply,signs[6]}, right{head,seen,reply,signs[6]}, cta. All 12 signs used exactly once.
   - F1/F2/F3/F5/F6 → template "cards" (reelgen/cards_reel.py): hook (≤ 6 words), sub, items (3–6, each ≤ 30 characters), cta.
   - VISUAL VARIETY (never the same template 3 times in a row; aim for every template each week):
     * template "tarot" (reelgen/tarot_reel.py) for F1 pick-a-card: hook, cards[3]{title,emoji,message}, cta. CTA = "comment 1, 2 or 3".
     * template "reveal" (reelgen/reveal_reel.py) for F3/F5 cinematic: lines[2-4] (*word* = gold), sign, tagline, cta.
     * template "souls" (reelgen/souls_reel.py) for soulmate/twin-flame messages: title, lines[2-4], cta ("send this to your person").
     * "split" and "cards" as before.
   - NICHE WINNERS (from research/sketch-niche-2026-11-01.md, 173 reels ≥100K). Use these for at least 1 of the 2 daily reels:
     * template "names" (reelgen/names_reel.py): name1, name2 (common US first names), cta "comment your names 👇 I'll write them next".
       Once real comments exist, take names from a real comment on our reels and set "reply_to": "@handle"; never invent a reply_to.
     * template "code" (reelgen/code_reel.py): title, title2, sub, cta "comment your CODE 👇". Vary title2 ("Soulmate?", "Twin Flame?", "Future Husband?").
     * template "sign" (reelgen/sign_reel.py): start_date = posting date (US Eastern, YYYY-MM-DD), message[2] (short, warm, no guarantees),
       cta "type 222 to claim it 🙏" (vary number: 111/333/777/888 or AMEN).
   - Comment-trigger CTAs work best (top niche reel: 14K comments from "comment 222"): use number/sign/card comment asks often.
   - Selling reels (F1, F2, F4) put "link in bio" in the caption, not in the video.
   - Honest only: entertainment framing, no guarantees, no fake testimonials, no income/health claims, no copying other creators' text or footage.
   - Caption: 1–2 short lines + 5–6 hashtags from: #soulmate #zodiac #zodiacsigns #astrology #twinflame #lovesigns #birthmonth #zodiacmemes #crush #situationship #astrologymemes #datinglife.
   - AUDIENCE = Tier-1 (US, UK, Canada, Australia), mostly women 18–34. Write in natural US English (US spelling: favorite, color),
     US/Western situations (texting, dating apps, situationships, ghosting, coffee dates, roommates, college/work life).
     No India-specific references, currency, festivals or Hinglish. Dates as "Nov 3", times as "11:02 pm".
   - MUSIC: every spec gets "music": "playful" (F0 memes, F6 debates), "dreamy" (F1, F2, F4 soulmate/selling) or
     "emotional" (F3 tributes, F5 reassurance). Use a different "seed" from the last 5 reels so tracks vary.
     Music is generated by reelgen/music.py (original, copyright-free) and added automatically when rendering.
     Never add copyrighted songs.
5. Render: `python3 reelgen/<template>_reel.py reels/NNN/spec.json reels/NNN/reel` (template name = file prefix: split, cards, tarot, reveal, souls, names, code, sign).
   Open reels/NNN/reel_cover.jpg and check nothing overlaps or is cut off; fix the spec once if needed.
   Check the mp4 has an audio stream (ffprobe); if not, re-run the render once.
6. Commit and push reels/NNN/ (Co-Authored-By trailer as usual). Wait until the raw URL of reel.mp4 returns 200 (check with a HEAD request, up to 2 min).
6b. REAL MUSIC (audio v2, 5 Nov 2026 — the code-generated music sounds fake): in the Higgsfield sandbox run
   `curl -sfO <raw>/reelgen/remix_music.py && python3 remix_music.py <raw url of reel.mp4> <spec music> <spec seed> reel_music.mp4`
   (swaps in a real instrumental from music/library.json, -14 LUFS). media_upload (video/mp4) → in the SAME sandbox command
   `curl -X PUT -H "Content-Type: video/mp4" -H "If-None-Match: *" --data-binary @reel_music.mp4 '<upload_url>'` → media_confirm.
   Use that Higgsfield URL as the video_url for steps 7 and 7b, and save it as "video_url" in spec.json.
   If Higgsfield is unavailable, publish the raw GitHub URL as before and log "audio v2 skipped" to data/errors.log.
7. Publish ONCE: POST `/17841459940404036/media` media_type=REELS, share_to_feed=true, thumb_offset=(duration_ms − 300),
   video_url=<Higgsfield URL from 6b, else raw url>, caption=<spec caption>.
   TRENDING SOUND — ON for EVERY reel (12 Nov 21:06 IST, owner: chart reel 018 with Audio API track 'Sunny Day' – Jonny Houlihan "views sky rocketed", avg watch +6 s vs any earlier reel).
   The plain /ig_audio trending list skews to Indian devotional/festival tracks (account is run from India) — do NOT use those. Instead use search_query
   (try "love", "romantic", "summer", "happy", "dreamy", plus the named chart songs) and pick an English, upbeat or soft-romantic track; 'Sunny Day' is a proven fallback but don't repeat it twice in a row.
   (owner 12 Nov: "use trending music in the USA" — Instagram Audio API, documented at
   developers.facebook.com/docs/instagram-platform/content-publishing/audio-api/): BEFORE creating the container,
   GET `/ig_audio?audio_type=music&user_id=17841459940404036` (no search_query = trending list; add `&search_query=<title>` to look up a named track).
   TOP-20 RULE (owner 15 Nov 16:58 IST: "use one of the Top 20 songs for reel"): FIRST search_query each of this week's US Reels top-20 in order and use the first EXACT title+artist match:
   Housewife – Tate McRae; Nicole Kidman – ADÉLA; Upside Down – Diana Ross; Linger – The Cranberries; Blue Moon – Zara Larsson; Training Season – Dua Lipa; BbY WOW – KAROL G; good mood – room waves; Everlong – Foo Fighters; Angel of My Dreams – JADE; What You Waiting For? – Gwen Stefani; Hold On, We're Going Home – Drake; Fade Into You – Mazzy Star; Time – Pink Floyd; Pure – SIENNA SPIRO; Autumn Days – Morunas; Cozy at Home – ALOHI STYLE; Little Life – Robert Gromotka; Patient Zero – Taylor Swift; November Rain – Guns N' Roses.
   Log which top-20 titles returned an exact match vs stock-only in data/errors.log ("TOP20 CHECK"). Business accounts may only get stock tracks (12 Nov test) — if no exact match, fall back to the rule below AND put the reel + the chosen top-20 song name in data/phone-finish.csv so the owner can add the real song in the Instagram app.
   Pick ONE track: prefer romantic / soft / dreamy / upbeat-pop titles that fit love content (this week's US Reels chart, 11 Nov:
   Linger – The Cranberries, Blue Moon – Zara Larsson, Housewife – Tate McRae, Upside Down – Diana Ross, Nicole Kidman – ADÉLA, Everlong – Foo Fighters);
   skip explicit, sad-breakup and Christmas tracks before 25 Nov; never use the same audio_id as either of the previous 2 reels (data/audio.csv).
   Add to the container POST: `audio_configuration={"audio_id":"<id>","audio_volume":100,"video_volume":0}` (video_volume 0 mutes our baked-in instrumental).
   Append `date,reel_id,audio_id,title,artist` to data/audio.csv after publishing.
   If /ig_audio errors (permission/unsupported) or the container fails WITH audio_configuration: retry ONCE without it, log the exact error to data/errors.log
   (first line "AUDIO API FAIL"), and say so in the run summary so the owner knows. Poll `/{creation_id}?fields=status_code,status` every 10 s up to 5 min.
   On FINISHED → POST `/17841459940404036/media_publish` creation_id=… → GET permalink.
   On ERROR → do not retry publishing; record the error in data/errors.log and stop.
7b. FACEBOOK REELS — STOPPED 10 Nov 2026. Test: the owner hand-uploaded a reel in the Facebook app and it went viral; every API-posted FB reel stayed at ~0. From now on the OWNER uploads Facebook reels himself (he re-uploads the best Instagram reel each day). The autopilot must NOT post reels to Facebook (stories to Facebook may continue). Old instructions kept below for reference only.
(old) Page id 1402297082968632 (Soulmate Signs).
   a) GET /1402297082968632?fields=access_token → keep the page token in a shell variable only (never print, log or commit it).
   b) POST /1402297082968632/video_reels upload_phase=start access_token=<page token> → video_id.
   c) POST https://rupload.facebook.com/video-upload/v21.0/<video_id> with headers "Authorization: OAuth <page token>" and
      "file_url: <same public raw/CDN video url used for Instagram>".
   d) POST /1402297082968632/video_reels upload_phase=finish video_id=<id> video_state=PUBLISHED access_token=<page token>
      description=<Instagram caption with "Link in bio ✨" → "Link on our Page ✨" — NEVER a URL (see Constants)> (face reels: keep "AI host ✨").
   e) If any Facebook step fails (e.g. missing permission or token conflict), log it to data/errors.log and continue — never block Instagram,
      never retry a publish twice. Log a separate performance.csv row with reel_id "FB-<video_id>" and format "<format> FB".
8. Append to data/performance.csv: `date,media_id,hook,format,,,,,,`. Commit and push.
9. Sundays (evening run only): add a dated entry to the Learning log in playbook.md — best and worst format by views/reel,
   one decision for next week. Keep the mix rules updated.

## QUEUED PROMO FIRST: before building any reel, if a promo/NNN/spec.json has queued=true and posted=false and its post_on matches this slot (or is in the past), post THAT video (video_url, caption, fb_description, thumb_offset_ms) with steps 7 + 7b instead of building, then set posted=true + ids. It counts toward the 2-reel cap.

## Captions (owner 13 Nov)
- NEVER add "(affiliate link · for fun)" / "(just for fun)" to captions or comments — owner hates it. End IG captions with "Curious what they look like? Link in bio ✨". The disclosure is on the sketch page (soulmatesigns.org/sketch) and in the FB Messenger auto-reply, where the actual affiliate link is.

## Reel slots (updated 7 Nov 2026, 8:30 PM IST — owner: "do what worked")
Evidence 7 Nov: handwriting soulmate check (no AI label) = 705 views + 6 comments in 4 h; AI-people promo reels (Instagram "AI content" label) = 1–163.
So ALL THREE daily reels are handwriting reels built with reelgen/check_reel.py in the Higgsfield sandbox (0 credits). No AI people, no voice promo.
- QUEUED PROMO FIRST rule above still applies.
- 12 Nov 21:06 IST CHANGE: MORNING and EVENING slots = PAUSE & FIND CHART reels (format promo-chart, reelgen/chart_reel.py) — queued as promo/019–025 with post_on dates; post the queued one for the slot. When none is queued, build a NEW chart (new topic + different theme than the last one: cream/blush/night) with chart_reel.py, never repeat a topic within 7 days. AFTERNOON = CHART too (15 Nov review: initial hearts 75–132 views = dead; zodiac chart 3,894 views/8 shares). All 3 IG slots = charts, new topic each time; zodiac/letter topics first. Soulmate-check notebook reels are paused (fell to 120–400 views).
- (SUPERSEDED 12 Nov 21:06 — morning is now a CHART reel) MORNING slot (7:41 AM ET) = SOULMATE CHECK (ai/PROMO.md "Style C", next unused entry in promo/checks.json "checks").
- AFTERNOON slot (4:41 PM ET) = INITIAL HEART (ai/PROMO.md "Style E", next unused entry in promo/checks.json "initials").
- (SUPERSEDED 12 Nov 21:06 — evening is now a CHART reel, see the line above) EVENING slot (7:41 PM ET) = INITIAL HEART again (Nov 12 review: initial heart M = 1,600 views + 14 shares, our top share driver; soulmate checks fell to 120–400 from repetition). Use the next unused letter in promo/checks.json "initials", never the same letter as the afternoon. Morning stays SOULMATE CHECK: take the next unused check in list order (new families bday/wait first) and never the same formula family as the previous check; use its "hook".
  If a REAL comment has two first names, tell the owner in the run summary (he films love checks).
- The owner also films + posts his own love % reel by hand from the app (not counted by the autopilot; ignore it in the cap).
- First run of each US day: still run the trend step and save data/trends/<date>.json.
- EVERY caption includes one SHARE or COMMENT ask AND a follow line: "Follow for tomorrow's check ✨" (9 Nov: ~5K views but only 2 followers). Facebook: never a URL ("Link on our Page ✨").
- If the Higgsfield sandbox is unavailable: post nothing in that slot and log it (do NOT fall back to AI-people reels).

## Daily story (owner request, 2 Nov 2026): exactly 1 story per US day, Instagram + Facebook
- MIDDAY run only (the run that starts between 12:00 and 16:00 US Eastern). That run does ONLY the story — no reel, no stats.
  The 7:41 AM / 7:41 PM runs never post stories. Skip if stories/<today US Eastern>/ already has a "posted" file.
- Write stories/<YYYY-MM-DD>/spec.json: {date, title ("today's love message" / "your sign for tonight" / "a message from the universe"),
  number (angel number, different from the last 7 stories), message (≤ 18 words, warm, no guarantees, not repeated from the last 14),
  cta ("reply 💜 if this is for you" or "reply with your sign ✨"), seed}. Render: python3 reelgen/story_card.py <spec> stories/<date>/story.jpg
- Commit + push; wait until the raw URL of story.jpg returns 200.
- Instagram: POST /17841459940404036/media media_type=STORIES image_url=<raw url> → poll status → POST media_publish.
- Facebook (page token as in 7b): POST /1402297082968632/photos url=<raw url> published=false → photo id;
  POST /1402297082968632/photo_stories photo_id=<id>. If Facebook fails, log and continue.
- Write stories/<date>/posted with the ids, commit + push. Never post more than 1 story per day.

## (OLD) Daily carousel post — PAUSED 7 Nov 2026 — replaced by 'Daily chart carousel' above (6 carousels got 0–1 views each at 0 followers). The AFTERNOON run (4:41 PM ET) now posts the SOULMATE CHECK reel (ai/PROMO.md Style C) instead.
## (old rules kept for when it is switched back on)
- (old carousel rule, inactive while paused) AFTERNOON run only (16:00–18:59 US Eastern). While carousels are paused this run posts the soulmate-check reel instead.
  Skip if posts/<today US Eastern>/ already has a "posted" file.
- Write posts/<YYYY-MM-DD>/spec.json: {title (listicle hook, e.g. "5 signs you've already met your soulmate",
  "your soulmate's vibe by zodiac element", "3 things your person will notice first"), kicker, items (3–5 × {head ≤ 4 words, body ≤ 12 words}),
  cta, caption (hook line + "which one is you? 👇" + "save this + send it to your person 💌" + "Curious what your soulmate looks like? Link in bio ✨"
  + 5 hashtags), seed}. Title must be new (not used in posts/*/spec.json). Same honesty rules as reels.
- Render: python3 reelgen/carousel.py <spec> posts/<date>  → slide1..N.jpg. Check slide1 and the last slide for overlaps. Commit + push; wait for raw URLs (200).
- Instagram: for each slide POST /17841459940404036/media image_url=<raw> is_carousel_item=true → child ids;
  POST /17841459940404036/media media_type=CAROUSEL children=<ids comma-separated> caption=<caption> → poll → media_publish.
- Facebook (page token as in 7b): for each slide POST /1402297082968632/photos url=<raw> published=false → photo ids;
  POST /1402297082968632/feed message=<caption> attached_media=[{"media_fbid":id},...]. If Facebook fails, log and continue.
- Write posts/<date>/posted with ids; add a performance.csv row (format "carousel"). Never more than 1 post per day.

## AI host face reels — PAUSED 7 Nov 2026 by owner ("stop AI host reels until we get 100K views"). Do NOT make or post face reels; face-reel days use the normal evening template reel. Resume only if data/approvals.txt contains "host resume".
## (old rules kept below for when it is resumed; budget was 10 reels in 30 days)
- Face-reel days (evening slot only): Nov 2, 5, 8, 11, 14, 17, 20, 23, 26, 29 (2026). All other slots stay faceless (0 credits).
- Nov 2 posts the finished test reel using tests/host001/post.json (caption, video_url, duration). video_url = https://d2ol7oe51mr4n9.cloudfront.net/user_3EzwJnQsE5b12PUKFrt1rTGUePG/bcd3d116-436b-4c02-871d-1715cd8d1c48.mp4
  (only after the owner has said "post" — check data/approvals.txt contains "host001 post").
- Nov 5 evening: post the pre-made tests/host002/post.json (same way as host001; check data/approvals.txt for "host002 post").
- Later face reels: follow tests/host001/NOTES.md (seed_audio hook ~6 s → intone 720p with [character sheet, selfie] → stitch in the
  Higgsfield sandbox with a sign/code/names body + host outro). Hard cap 52 credits per reel; get_cost first; never use 1080p;
  never retry a paid generation automatically. If Higgsfield tools are not available in the run, or balance < 60, post a faceless reel instead and log it.
- Every face-reel caption starts with "AI host ✨". Never claim she is a real psychic or a real person.
- Owner chose option B (1 Nov): label face reels only, not the profile. After a face reel publishes, the run's final message must
  say: "Face reel posted: <permalink> — open it in Instagram → ⋯ → Edit → turn on 'AI info' (AI label)". Faceless reels need no label.
  (Instagram's own post composer has an 'Add AI label' switch; manual posts of face reels must switch it on.)

## Safety limits
- Never more than 3 published reels per calendar day (US Eastern) — owner raised it from 2 to 3 on 7 Nov 2026. Check data/performance.csv first.
  ONE-DAY OWNER EXCEPTION: 2026-11-07 (ET) allows 3 reels = promo 001 (posted), promo 003 (check, posted on owner request) and promo 002 (queued for the 7:41 AM ET slot).
- If the API returns an error about spam, action blocks or limits: stop and log it. Follow 'IG REEL FIRST' at the top (6 h pause only if nothing went live; no pause if the post is live).
- Never change the bio, follow/like/comment, or DM anyone.

# הגשות 27.12.2026 (2) - Thinkz ו-Koi - הנחיה ל-Muse

Roy ביקש שתגיש את שתי המשרות האלה (Roy in chat, 27.12.2026 10:48). אף אחת מהן עוד לא הוגשה. זה קובץ נפרד מ-`2026-12-27-muse-handoff.md` (Begun, Intuit, ServiceNow, Synopsys).

לפני שמתחילים:
1. לקרוא את `AGENTS.md` ואת `WORKFLOW.md`, ולהוסיף שורת Claim ב-`ACTIVITY.md`.
2. לחפש ב-Gmail, כולל ב"נשלח", `sporanetwork`, `Thinkz` ו-`Customer Engineer`. אם כבר יש מייל שנשלח או אישור הגשה, לא להגיש שוב.
3. לוודא ש-Roy קרא ואישר את המייל ל-Thinkz, כי הסיפור על הבאג יוצא בשמו. אם הוא לא אמר שאישר, להראות לו את המייל ולחכות.

**קורות החיים** נמצאים ב-Google Drive, בתיקייה `קורות חיים- Resume , CV` > `הגשות 27.12.2026 - Thinkz, Koi`, ובאותם שמות גם ב-`cvs/` בריפו.

| סדר | משרה | איך מגישים | קו"ח | קובץ משרה |
|---|---|---|---|---|
| 1 | Thinkz (Spora) - Junior Full-Stack Engineer | מייל ל-careers@sporanetwork.ai | `Roy_Carmelli_CV_Spora_FullStack.pdf` | `applications/thinkz-spora-junior-full-stack-engineer.md` |
| 2 | Palo Alto Networks (Koi) - Customer Engineer, Contractor | LinkedIn, מהחשבון של Roy | `Roy_Carmelli_CV_PaloAlto_Koi.pdf` | `applications/palo-alto-koi-junior-customer-engineer.md` |

## 1. Thinkz (Spora)
- המודעה: https://devjobs.co.il/job-details/4503079187
- המודעה מבקשת קו"ח ושני דברים שבנית עם קישורים, ועל אחד מהם סיפור על באג. אפשר להגיש שם או במייל. **שולחים רק במייל**, כי שם יש מקום לכל זה, ולא מגישים גם ב-LinkedIn.
- לשלוח מה-Gmail של Roy, כטקסט פשוט, עם קובץ ה-PDF מצורף. אם אי אפשר לצרף את הקובץ, לעצור ולהגיד ל-Roy, ולא לשלוח בלעדיו.

**To:** careers@sporanetwork.ai
**Subject:** Junior Full-Stack Engineer - Roy Carmelli
**Attachment:** `Roy_Carmelli_CV_Spora_FullStack.pdf`

```text
Hi,

I'd like to apply for the Junior Full-Stack Engineer role. I'm a third-year Computer Science and Neuroscience student at Bar-Ilan, and I build full-stack apps with AI (mostly Claude Code), from the idea to production. My CV is attached.

Two things I built:

1. Fit Check, a wardrobe app. You photograph your clothes, it cuts out and tags each garment, and every morning it picks an outfit that fits the weather and the day. You can also manage the wardrobe by chatting with Claude, through an MCP server I built for it. TypeScript, React Native (Expo), Supabase.
App (Google sign-in): https://fit-check-il.vercel.app
Code: https://github.com/Royc4515/fit-check

2. Nechita Raka, a site for first-year students at Bar-Ilan: links, guides, a course browser and an AI chat that answers only from the site's content. It's live, with over 1,500 page views. JavaScript, Node.js, Postgres.
Site: https://nechita-raka.vercel.app
Code: https://github.com/Royc4515/nechita-raka

The bug, from Fit Check:
When you add a garment, the app asks Claude if you already own it. That check was sometimes skipped and nothing on the screen showed it, because a failed check returned the same answer as "not a duplicate".
I found it in the log I keep of every AI call. 15 of 144 tagging and duplicate-check calls had failed with the same error: the image was sent as PNG but was really a JPEG. Some files in storage were named .png and held JPEG bytes, and the code trusted the file name.
I added a small function that reads the image type from the file's first bytes, and used it in both places that send images to Claude.
The change: https://github.com/Royc4515/fit-check/pull/15

Thanks,
Roy Carmelli
+972 54-728-7807
```

## 2. Palo Alto Networks (Koi)
- המודעה המלאה: https://www.devjobs.co.il/job-details/4499341211 . הכפתור Apply שם דורש חשבון DevJobs, ולא ידוע על חשבון כזה ל-Roy, אז לא מגישים משם.
- מגישים ב-LinkedIn. להתחיל מהפוסט ש-Roy שלח: https://www.linkedin.com/feed/update/urn:li:share:7540358621197594624/ . אם הוא לא מוביל למשרה, לחפש ב-LinkedIn Jobs `Customer Engineer -Contractor` של Palo Alto Networks, תל אביב (מספר המודעה 4499341211).
- לוודא לפני ההגשה: Customer Engineer, קבלן, 9 חודשים, Koi, תל אביב. אם המודעה סגורה, לכתוב את זה בקובץ המשרה ולא להגיש משהו דומה במקום.
- אם LinkedIn מעביר לאתר אחר, למשל של חברת ההשמה, לכתוב ב-Notes את שם האתר ואת הקישור לפני שממלאים.
- רק אם יש שדה חופשי או מכתב:

```text
I'm a third-year Computer Science and Neuroscience student at Bar-Ilan. I build and run my own live products in Python, TypeScript and Node.js, and I like getting to the root cause of a bug. In one of my apps, about 10% of the image calls to the AI were failing silently, because some .png files were really JPEGs. I found it in the logs and fixed it. I've also trained medics and soldiers in the IDF, so I'm used to explaining things clearly to people who aren't technical.
```

## כללים
- לענות רק לפי מה שכתוב בקו"ח של אותה משרה. לא להוסיף ניסיון או כלים. במיוחד ב-Koi: אין ל-Roy ניסיון בסייבר, ולא ניסיון עם לקוחות בסביבת ייצור.
- שדה רשות שעלול לפסול, כמו תאריך סיום מדויק: להשאיר ריק. בשדה חובה או בשאלה ישירה התשובה היא האמת: סיום בפברואר 2028, התואר עוד לא הושלם.
- לעצור ולשאול את Roy: זמינות, היקף משרה, שעות, תאריך התחלה, שכר וציון ממוצע.
- צעדים ש-Roy עושה בעצמו: פתיחת חשבון וסיסמה, תנאי שימוש ופרטיות, הצהרות, זכאות לעבוד בישראל או מעמד חוקי, ומספר זהות.
- לא לאשר דיוור, הודעות SMS או Talent Community, ולא לסמן מעקב אחרי החברה.
- הגשה נחשבת רק אם המייל נמצא בתיקיית "נשלח" (Thinkz), או שהופיע דף אישור או הגיע מייל אישור (Koi).

## אחרי כל הגשה
רק אחרי האישור: לעדכן בקובץ המשרה `status: submitted`, `applied`, `gmail`, `next_step` ו-`follow_up` (שבועיים קדימה), להוסיף שורה מתוארכת ב-Notes ורשומה ב-`ACTIVITY.md`, ולדחוף ל-main. אם ההגשה נעצרה, להשאיר `not-submitted` ולכתוב איפה.

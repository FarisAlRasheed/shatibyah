# App Store Connect answers

Every form in App Store Connect, in the order it asks, with the answer to give.

## New App

| Field | Answer |
|---|---|
| Platforms | iOS |
| Name | see `listing-ar.md` |
| Primary language | Arabic |
| Bundle ID | `com.farisalrasheed.shatibyah` (can never change) |
| SKU | `shatibyah-ios` |
| User access | Full access |

## App Information

| Field | Answer |
|---|---|
| Subtitle | see `listing-ar.md` |
| Category, primary | Education |
| Category, secondary | Reference |
| Content rights | "Yes, it contains, shows, or accesses third-party content" → tick "I have all necessary rights" (only once the permissions in the plan are in writing) |
| Age rating | 4+ (answers below) |
| License agreement | Apple's standard EULA |

## Age rating questionnaire

Answer **None / No** to every item:

- In-app controls: Parental Controls — No; Age Assurance — No.
- Capabilities: Unrestricted Web Access — No (the app opens only fixed links: the reciter's source page and a mailto: email link); User-Generated Content — No (notes stay on the device and are never shared with others); Social Media — No; Messaging and Chat — No; Shared Location — No; Advertising — No.
- Mature themes: Profanity or Crude Humor; Horror/Fear; Alcohol, Tobacco or Drugs; Dating — all None.
- Medical or Wellness: Medical Information; Health or Wellness Topics — None.
- Sexuality or Nudity: all None.
- Violence: all None.
- Chance-based activities: Gambling; Simulated Gambling; Contests; Loot Boxes — all None.

Result: **4+**.

## Pricing and Availability

| Field | Answer |
|---|---|
| Price | Free (USD 0) |
| Availability | All countries and regions |
| In-app purchases | None |
| iPad and iPhone apps on Apple silicon Mac | Allow (the app has a Mac side-panel layout) |
| Apple Vision Pro | Allow, or untick if not tested |

## App Privacy

| Field | Answer |
|---|---|
| Privacy policy URL | `https://shatibyah.vercel.app/privacy.html` |
| Data collection | "No, we do not collect data from this app" |
| Result shown on the store | Data Not Collected |

Why this is true: the app has no account, no server, no analytics and no crash reporting. Notes, bookmarks, plans and settings stay in the app's storage on the device. A backup is a file the user saves where they choose. The email contact button opens the mail app with a message the user sends themself; the app does not send it.

## Export compliance

`ITSAppUsesNonExemptEncryption = NO` is in `Info.plist`, so App Store Connect does not ask on each upload. If it ever asks: "None of the algorithms mentioned above" (the app uses only Apple's built-in HTTPS).

## Version 1.0 page

| Field | Answer |
|---|---|
| Screenshots | `screenshots/iphone-6.9/`, `screenshots/iphone-6.3/`, `screenshots/ipad-13/` (same order as the file numbers) |
| Promotional text, description, keywords | `listing-ar.md` |
| Support URL | `https://shatibyah.vercel.app/support.html` |
| Marketing URL | leave empty, or the web app's address |
| Version | 1.0 |
| Copyright | `2026 Faris AlRasheed` (© is added by Apple) |
| Routing app coverage file | none |
| Sign-in required | No (untick "Sign-in required") |
| Release | Manually release this version |

## Contact for App Review (not shown to users)

First name, last name, phone, email: the owner's own details.

## Notes for App Review

Paste this (English; reviewers read English):

```
Thank you for reviewing this app.

What it is: a study app for the Shatibiyyah (Hirz al-Amani), the classical Arabic poem on the seven Qur'anic readings, for students who memorize it. The interface is in Arabic.

No account or sign-in is needed. Everything works offline.

Native features beyond a website:
- Both complete recitations (several hours of audio) are bundled in the app and play without a network connection.
- Playback continues in the background and with the screen locked, with lock-screen and Control Centre controls, including the repeat engine and its pauses between repeats.
- Alternate home-screen icons: Settings (الإعدادات) > App icon (أيقونة التطبيق).
- Backup and restore through the iOS share sheet and Files: Settings > Backup.
- iPad layouts for all orientations and split view.

How to try the main features:
1. Reading tab (القراءة): tap any verse, then «تشغيل من هنا» to play from that verse.
2. In the player, tap the repeat chip (×1) to repeat a verse, or the ⋯ button for detailed repeat of a range or a chapter.
3. Lock the device: playback continues and can be controlled from the lock screen.
4. Memorization tab (الحفظ): «ابدأ الخطة» creates a daily memorization plan.
5. Tap a red or green word to see the meaning of the reader code or the Qur'anic word.

Content and rights: the poem (6th century AH) is in the public domain. The edited text, the two recordings and the commentary are used with the permission of their rights holders; we can provide the permission messages on request.

Privacy: the app collects no data. Everything the user writes stays on the device.
```

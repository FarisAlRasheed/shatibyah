# App Store plan (2026-11-29)

How to put «الشاطبية» on the Apple App Store. This replaces the iOS parts (phases 1 and 2) of `STORE-PLAN.md`; the Android parts there still stand.

Everything the store needs is in this folder:

| File | What it is |
|---|---|
| `app-store/listing-ar.md` | Arabic store listing: name, subtitle, promo text, description, keywords |
| `app-store/listing-en.md` | English listing (optional second language) |
| `app-store/connect-answers.md` | Every App Store Connect form: category, age rating, privacy, encryption, content rights, price, review notes |
| `app-store/screenshots/` | iPhone 6.9" (8), iPhone 6.3" (8) and iPad 13" (3) screenshots, ready to upload |
| `app-store/raw/` | The plain simulator screenshots they are made from |
| `app-store/make_screenshots.mjs` | Rebuilds the framed screenshots from `raw/` (captions are in this file) |
| `app-store/check.py` | Checks text lengths, keyword bytes and screenshot sizes against Apple's limits |
| `../public/privacy.html` | Privacy policy page (goes live on Vercel with the next push) |
| `../public/support.html` | Support page (same) |
| `../ios/App/App/PrivacyInfo.xcprivacy` | The app's privacy manifest |

## Apple's requirements, checked on 2026-11-29

Sources: Apple's own pages (links at the end). Where a rule matters for this app, the right column says how we meet it.

| Requirement | Rule | This app |
|---|---|---|
| Developer account | Apple Developer Program, 99 USD a year | **Owner must confirm it is paid** (team `2H7RPCVF3Q` is set in Xcode) |
| Build tools | Since 28 Apr 2026: Xcode 26 or later, iOS 26 SDK | Xcode 27.0 on this Mac ✓ |
| Minimum iOS | Since 9 Sep 2026: target iOS 13 or later | iOS 15 ✓ |
| App name | 30 characters max, unique on the store | «الشاطبية - حرز الأماني» (22) |
| Subtitle | 30 characters max | 27 ✓ |
| Promotional text | 170 characters max, can change any time without review | ✓ |
| Description | 4,000 characters max, plain text | ✓ |
| Keywords | 100 **bytes** max (an Arabic letter is 2 bytes, so about 45 letters), comma separated | checked by `check.py` |
| Screenshots | 1 to 10 per size, PNG or JPEG, no transparency. Required: iPhone 6.3" (1206 × 2622) or a larger set Apple scales down, and iPad 13" (2064 × 2752) because the app runs on iPad | All three sets made |
| Support URL | Required; must lead to real contact details | `support.html` |
| Privacy policy URL | Required, **and** a link inside the app | `privacy.html` + link in «عن التطبيق» |
| Copyright | Required, e.g. "2026 Faris AlRasheed" | in `connect-answers.md` |
| Age rating | New questionnaire (4+, 9+, 13+, 16+, 18+) | All answers "No" → 4+ |
| App privacy | "Nutrition label" answers | Data Not Collected |
| Privacy manifest | `PrivacyInfo.xcprivacy` in the app | Added; Capacitor ships its own |
| Export compliance | Declare encryption use | `ITSAppUsesNonExemptEncryption = NO` added to Info.plist |
| 2.3 Accurate metadata | Screenshots must show the real app | Screenshots are taken from the app in the simulator |
| 2.3.9 / 5.2 Rights | You must hold rights to all content, icon and screenshots | **See risk 1** |
| 4.2 Minimum functionality | Must be more than a repackaged website | **See risk 2** |
| 1.1.5 Religious texts | No inaccurate or misleading quotations | Text follows the printed edition; content review done 2026-11-28 |
| 1.5 Contact | Easy way to contact the developer | Email (farisalrasheed.dev@gmail.com) in the app and on the support page |

## Risks

1. **Content rights (highest risk).** App Store Connect asks "Does your app contain third-party content?" Answer yes and confirm you hold the rights. The rights holders of a-alqasim.com gave permission for both recordings on 2026-11-28. Still to confirm in writing: the edition's text (ed. عبد المحسن القاسم), the calligraphy used for the icon, and «الوافي» (عبد الفتاح القاضي, d. 1982, still under copyright). Keep the permission messages; Apple can ask for them, and a complaint from a rights holder removes the app. If «الوافي» has no permission by submission day, hide it in the store build.
2. **Guideline 4.2 (web-view apps).** The same app is also a website, which reviewers check. Our answer, written in the review notes: everything works offline with all recordings inside the app, playback continues on the lock screen with Control Centre controls, the detailed repeat engine, alternate home-screen icons, backups through the iOS share sheet, and the memorization plan. Lock-screen controls and audio interruptions must be tested on a real iPhone before submitting, because reviewers try them.
3. **App size.** With both reciters the app is about 145 MB (Haleem 72 MB + al-Faqeeh). Apple allows up to 4 GB, but downloads over 200 MB ask for confirmation on cellular. We are under that line; do not add a third reciter inside the app without rethinking this.
4. **Name taken.** If «الشاطبية - حرز الأماني» is refused as a duplicate, use «متن الشاطبية - القراءات السبع». The name under the icon stays «الشاطبية» either way (that is `CFBundleDisplayName`, separate from the store name).
5. **Data loss.** iOS can clear web-view storage. Users' plans and notes live there. Before release, keep a second copy in native storage (old "phase 2"), or at least tell users to make backups (the app already says this).

## Steps

### Step 1. Owner tasks (only you can do these)

1. Confirm or buy the Apple Developer Program membership (developer.apple.com/programs). Enrolment takes one to two days.
2. Collect written permission for the edition text, the calligraphy, and «الوافي».
3. Check the support contact: `support.html` and the app show only farisalrasheed.dev@gmail.com (WhatsApp number removed 2026-11-30).
4. Approve the store name, texts and screenshots in this folder.

### Step 2. Make the build release-ready (Claude, in this repo)

Done in this commit:
- `PrivacyInfo.xcprivacy` (no tracking, no data collected, no required-reason APIs in the app's own code; Capacitor ships its own manifest). Registered in the Xcode project and checked inside a simulator build.
- `ITSAppUsesNonExemptEncryption = NO` in Info.plist (skips the export question on every upload).
- Privacy policy link in الإعدادات ← عن التطبيق.
- `public/privacy.html` and `public/support.html`.

Still to do, after you approve:
1. Real-iPhone checks: lock screen and Control Centre, phone call interruption, headphones unplugged, repeat with pauses in the background, backup share sheet, iPad rotation and split view.
2. Native second copy of user data (risk 5).
3. Set version 1.0, build 1 (already set) and archive: Xcode → Product → Archive → Distribute → App Store Connect.

### Step 3. App Store Connect (you, with the texts from this folder)

1. appstoreconnect.apple.com → Apps → + → New App: platform iOS, name, primary language **Arabic**, bundle ID `com.farisalrasheed.shatibyah`, SKU `shatibyah-ios`, full access.
2. App Information: subtitle, category, content rights, age rating (copy from `connect-answers.md`).
3. Pricing and Availability: free, all countries.
4. App Privacy: privacy policy URL, then "Data Not Collected".
5. Version 1.0 page: screenshots, promo text, description, keywords, support URL, copyright, review notes. Add English as a second localization with `listing-en.md` (optional).

### Step 4. TestFlight

1. Upload the archive; it appears in TestFlight after processing (10 to 30 minutes).
2. Install on your iPhone and iPad through the TestFlight app and run the checks from step 2 again on the store build.
3. Optional: add a few outside testers (needs a short beta review).

### Step 5. Submit for review

1. Select the build on the version page → Add for Review → Submit.
2. Review usually takes 1 to 3 days. If rejected, reply in App Store Connect's Resolution Center; Claude can draft the reply.
3. Choose manual release, so you press "Release" yourself after approval.

### Step 6. After release

1. Check the listing on a real device and in Arabic and English.
2. Updates: bump `MARKETING_VERSION`, write "What's New" (required from 1.1 on), archive, submit.
3. Renew the developer membership yearly, or the app leaves the store.

## Sources

- Screenshot specifications: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Upcoming requirements (SDK, minimum iOS, age rating): https://developer.apple.com/news/upcoming-requirements/
- Platform version information (text limits, support URL, copyright): https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
- App Review Guidelines (1.1.5, 1.5, 2.3, 4.2, 5.1.1, 5.2): https://developer.apple.com/app-store/review/guidelines/
- Age ratings: https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions
- Privacy manifest files: https://developer.apple.com/documentation/bundleresources/privacy-manifest-files

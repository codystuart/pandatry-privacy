# Privacy Policy — Pandatry (UltimatePantryTracker)

**Last updated:** 2026-12-18

Pandatry (`com.pandatry`) is a local-first Android app for
tracking household pantry items, expiry dates, shopping lists, and recipes. This
policy describes what data the app stores, when data leaves your device, and how
device permissions are used.

## Summary

- **No account or sign-in.** The developer does not operate a server or collect
  or store your personal data.
- **No tracking, analytics, crash-reporting SDKs, ads, or third-party login.**
- **Local-first storage.** Your pantry, shopping list, recipes, cook/waste logs,
  and preferences are stored on your device.
- **User-controlled export.** Backup export writes a local JSON file to a
  location you choose; the app never uploads it.
- **Limited network use.** Internet access is used only to query two public
  food/recipe APIs (Open Food Facts and TheMealDB) as described below.

## Data Stored on Your Device

Everything you enter in the app is stored locally in an on-device SQLite/Room
database and Android `SharedPreferences`:

- **Pantry items** (names, categories, quantities, units, expiry dates, and
  optional scanned barcode numbers)
- **Shopping list items**
- **Recipes** (recipes you create manually and recipes you choose to import)
- **Usage history** (local logs of cooked recipes and discarded items)
- **Barcode lookup cache** (product name, brand, and mapped category returned by
  Open Food Facts, saved on-device so re-scanning works offline)
- **App preferences** (theme mode and daily expiry notification settings)

### Deletion and Device Backups

Deleting items inside the app removes them from view (entries are kept as local
tombstones to support undo and future offline-first sync). You can permanently
erase all app data at any time by clearing the app's storage in Android
Settings or uninstalling the app.

**Backup export.** The Backup section in Settings writes a JSON copy of your
pantry, shopping list, and recipes to a file at a location you pick in the
system file picker. The app never transmits that file anywhere; it stays
wherever you save it, under your control.

Because Android's standard Auto Backup (`allowBackup`) is enabled, if you have
Google Backup enabled on your device, Android may back up your local app data to
your own Google account under Google's privacy policy. You can manage or disable
device backups in your Android system settings.

## What Leaves Your Device (and When)

The app has no developer-hosted backend. Network requests are made over HTTPS
only to the two third-party services below. As with any web request, these
services receive standard HTTP connection metadata (such as your IP address and
default HTTP headers).

### 1. Open Food Facts (Barcode Product Lookups)

- **When:** Only when you scan a barcode that is not already in your pantry and
  not already stored in the on-device barcode cache.
- **Endpoint:** `https://world.openfoodfacts.org/api/v2/product/{barcode}.json`
- **Data sent:** Only the scanned barcode number. No account ID, device ID, or
  other pantry data is sent.
- **Caching:** Returned product details (product name, brand, and mapped
  category) are cached locally on your device so subsequent scans of the same
  barcode do not contact Open Food Facts again.
- **Third-party policy:** Requests are subject to the
  [Open Food Facts Privacy Policy](https://world.openfoodfacts.org/privacy).

### 2. TheMealDB (Recipe Search, Suggestions, and Import)

- **When and what is sent:**
  - **Recipe search:** When you search for a recipe in the import sheet, the
    meal name you type is sent to
    `https://www.themealdb.com/api/json/v1/.../search.php?s={query}`.
  - **Pantry-based recipe suggestions:** When you open the **Recipes** tab while
    your pantry has items (or tap Shuffle on the *Suggested for you* card), the
    app selects up to three active pantry items (prioritizing items expiring
    soon and proteins) and queries
    `https://www.themealdb.com/api/json/v1/.../filter.php?i={ingredient}` using
    the item name (and up to three of its longest words) to find matching meal
    ideas. No quantities, expiry dates, or other pantry details are sent.
  - **Recipe preview and import:** When you preview or import a suggested meal,
    its TheMealDB meal ID is sent to
    `https://www.themealdb.com/api/json/v1/.../lookup.php?i={idMeal}` to fetch
    the full ingredients and instructions.
- **Storage:** Imported recipes are saved locally on your device.
- **External links:** Tapping the *From TheMealDB* link on a recipe opens that
  meal's webpage (`https://www.themealdb.com/meal/{idMeal}`) in your device's
  web browser.

## Permissions and On-Device Services

- **Camera (`CAMERA`, optional):** Used only while the barcode scanner screen is
  open. Camera frames are processed on-device using Android CameraX and Google
  ML Kit Barcode Scanning (bundled on-device model). The app does not save or
  upload photos, video, or camera frames. Note that Google's ML Kit library may
  collect aggregated SDK diagnostic/usage metrics under
  [Google's Privacy Policy](https://policies.google.com/privacy) (never camera
  images or barcode contents).
- **Notifications (`POST_NOTIFICATIONS`, optional):** Used only to show a local
  daily summary of expired or expiring-soon items. Checks are scheduled entirely
  on-device with Android WorkManager; no push notification service is used.
- **Internet (`INTERNET`):** Used exclusively for the Open Food Facts and
  TheMealDB HTTPS requests described above.

## No Tracking, Analytics, or Advertising

Pandatry does not include advertising SDKs, analytics SDKs, crash-reporting
services, or cross-app tracking. We do not sell, rent, or share personal data.

## Children's Privacy

Pandatry is a general-audience household utility and is not directed to children
under 13 (or the equivalent minimum age in your jurisdiction). Because the app
requires no account and does not collect personal information on developer
servers, we do not knowingly collect personal information from children.

## Third-Party Data Attributions

- **Open Food Facts:** Product data © Open Food Facts contributors, licensed
  under the
  [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/)
  ([world.openfoodfacts.org](https://world.openfoodfacts.org)).
- **TheMealDB:** Recipe data © TheMealDB, licensed under
  [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/)
  ([www.themealdb.com](https://www.themealdb.com)).

## Changes to This Policy

If the app's data practices change (for example, if optional cloud sync is added
in a future release), this policy will be updated and the "Last updated" date at
the top will be revised.

## Contact

If you have questions about this privacy policy, contact the developer at:

- **Developer / Contact:** `[Developer Name — contact@example.com]` *(placeholder — replace before publishing)*

# fix_fit

**Fix intermittent FIT data exported from Strava for Apple Watch workouts**

---

## Why?

Apple Watch users have no straightforward way to export a single `.fit` file containing *complete* HR and speed data.
Strava’s “Download Original” FIT exports only include sparse data points (like heart rate and speed polled infrequently), causing gaps in the data.

**Insta360 Studio** (and other apps) interpret these gaps as zeros, making your pace and HR look like they’re constantly dropping to zero between measurements — which is misleading.

---

## What does this script do?

* Parses Strava-exported `.fit` files
* Interpolates missing data (e.g., HR, speed) between recorded points
* Fixes timestamp formats to FIT epoch seconds
* Scales values properly for FIT compliance
* Exports a new `.fit` file that Insta360 Studio and other tools can import showing *smooth* HR and pace data

---

## Usage

### Step 1: Record your run on Apple Watch and upload to Strava

### Step 2: Download your FIT file from Strava

* Go to your run on Strava
* Click **Download Original** (not GPX!)

### Step 3: Convert and fix the FIT file

```bash
uv run main.py input.fit output.json --interpolate
node write_fit.js output.json output_fixed.fit
```

### Step 4: Import into Insta360 Studio

* Open Insta360 Studio
* Go to **Stats > Data Source > Local Data**
* Select your fixed FIT file `output_fixed.fit`

---

## Requirements

* Python 3.14+ + `fitparse`
* Node.js 22+ + `fit-encoder`

Install deps:

```bash
uv add fitparse
npm install fit-encoder
```

---

## Quick Notes

* The Python script extracts and interpolates missing data
* The Node.js script re-encodes with correct FIT scaling and timestamp format
* Works best on runs with missing intermediate HR/speed samples
* Outputs a file compatible with Insta360 Studio and similar software
* This will be reworked to make more user-friendly in the future
# Career Watch

Stop refreshing company career pages. Career Watch checks them for you every
hour and sends an alert to your phone or email when a **new** job matches the
words you care about.

- **Free.** It runs on GitHub's computers, so yours can be switched off.
- **No coding needed.** You do the whole setup in your web browser.
- **Takes about 15 minutes.**

It comes filled in with Jamaican companies as examples. You can swap in any
company you like.

---

## Setup

### 1. Make your own copy
1. Create a free account at [github.com](https://github.com) and sign in.
2. Make your copy. Pick **one**:

   **Option A: private copy (recommended).** Go to
   [github.com/new/import](https://github.com/new/import). Paste
   `https://github.com/lejumpp/career-watch` as the old repository's URL,
   give your copy a name, choose **Private**, and click **Begin import**.

   **Option B: fork.** Come back to this page and click **Fork** (top right),
   then **Create fork**. This is quicker and has no monthly limit, but a fork
   is **public**. Anyone can see which companies and job words you watch, and
   which jobs you were alerted about. That's fine if nobody minds, but not if
   you're job hunting while employed.

   Do all the steps below in your copy.

A private copy gets 2,000 free GitHub minutes a month. That's enough for most
setups, but sites that use `js: true` take longer to check and can use it up.
Running it with Docker (below) is free and keeps everything on your own
machine.

"Commit changes" is GitHub's name for **Save**. You'll see it in the next step.

### 2. Choose your companies and job words
Click the file `config.yaml`, then the **pencil** icon to edit it.

- Under `keywords`, list the words you want in a job title, such as
  `accountant`, `nurse` or `driver`.
- Under `exclude`, list words you want to skip.
- Under `companies`, give each one a `name` and a `url`. The `url` is the page
  that **lists the jobs**, not the company's home page. Open that page in your
  browser and copy the address.

Keep the spaces at the start of each line exactly like the examples. The
easiest way to add a company is to copy a whole block and change it:

```yaml
  - name: Company Name
    url: https://example.com/careers
    js: false
```

Click **Commit changes** when you're done.

### 3. Choose how to get alerts
Set up at least one: phone, email, or both.

**Phone:** install the free **ntfy** app (Play Store or App Store), tap **+**,
and subscribe to a name that is long and random, at least 20 characters, such
as `maria-jobs-7f3k9q2x8vd4m1ztb`. This name is your "topic". It works like a
password: anyone who knows it can read your alerts and send you fake ones.

**Email (Gmail):** turn on 2-Step Verification on your Google account, then go
to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords),
create an app password called "Career Watch", and copy the 16 characters.
This is not your normal Gmail password, but it does give full access to
that mailbox. Use a separate Gmail account just for sending alerts, and delete
the app password on that same page if you think it has leaked.

### 4. Give Career Watch your alert details
In your copy on GitHub, go to **Settings → Secrets and variables → Actions**.
Click **New repository secret** and add the ones you need, one at a time.
Type each name exactly as shown.

| Name             | What to paste                     | Needed for |
|------------------|-----------------------------------|------------|
| `NTFY_TOPIC`     | your ntfy topic                   | phone      |
| `EMAIL_FROM`     | your Gmail address                | email      |
| `EMAIL_PASSWORD` | the 16-character app password     | email      |
| `EMAIL_TO`       | where to send alerts, if not the same Gmail | optional |

GitHub hides secrets, even from you after you save them.

### 5. Turn it on
1. Click the **Actions** tab. If you see a green button to enable workflows, click it.
2. Click **Career Watch** on the left. If you see **Enable workflow**, click it.
3. Click **Run workflow**, then the green **Run workflow** button.

After a few minutes you should get an alert listing the matching jobs that are
posted right now. From then on it checks every hour and only tells you about
new ones.

---

## If something goes wrong

| Problem | What to do |
|---------|------------|
| The run has a red ✗ and says "No alert was delivered" | Check your secrets (step 4). The jobs are sent on the next successful run. |
| No alert arrived | Open the **Actions** tab, click the latest run, then **check** to see what happened. Make sure your secret names match the table exactly. |
| The run has a red ✗ right after you edited `config.yaml` | A line probably has the wrong number of spaces. Compare it with the examples. |
| A company shows `0 match(es)` but has jobs you want | Check your keywords. If those are right, change that company to `js: true`. |
| You want all current matches sent again | Delete `seen_jobs.json` (see step 1), then run the workflow again. |
| Alerts stopped after a long quiet period | GitHub pauses schedules after 60 days without activity. Open the **Actions** tab and enable the workflow again. |

Checks can start a few minutes late. That's normal for GitHub.

Some websites block automated visits or build their pages in unusual ways, so
Career Watch may not work with every company.

---

## Staying safe
- Treat links in alerts like any link in an email. They come from the company's
  website, so a hacked site could put a bad link there.
- Never put passwords or your ntfy topic in `config.yaml`. Use secrets (step 4)
  or the `.env` file.
- Found a security problem? See [SECURITY.md](SECURITY.md).

---

## Run it with Docker (your own server or homelab)

You need [Docker](https://docs.docker.com/get-docker/). You don't need to fork.

1. Download this project (**Code → Download ZIP**) and unzip it.
2. Edit `config.yaml` as in step 2 above.
3. Create a file named `.env` next to it with your alert details (see step 3):

   ```
   NTFY_TOPIC=your-topic-name
   EMAIL_FROM=
   EMAIL_PASSWORD=
   EMAIL_TO=
   ```

4. In that folder, run:

   ```bash
   docker compose up -d
   ```

It checks right away, then every `check_every_minutes`. See what it's doing
with `docker compose logs -f`. After editing `config.yaml`, run
`docker compose restart`; after editing `.env`, run `docker compose up -d`.

To get the latest version:

```bash
docker compose pull
docker compose up -d
```

To have all current matches sent again (this erases the seen-jobs list):

```bash
docker compose down -v
docker compose up -d
```

## For developers

Run it on your own computer:

```bash
pip install -r requirements.txt
python career_watch.py          # one check
python career_watch.py --loop   # check every hour
```

For `js: true` sites: `pip install playwright && playwright install chromium`.

## License

[MIT](LICENSE): free to use, change and share.

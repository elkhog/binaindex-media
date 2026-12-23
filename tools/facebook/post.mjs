// Publishes the daily posts to the Bina Index Facebook Page.
// Reads the same files as the WhatsApp poster: posts/<date>/wa/<slot>.json
// {caption, media}. A git tag fb/<date>/<slot> marks a slot as handled, so
// repeated or overlapping runs never publish the same slot twice.
import { readFile } from 'node:fs/promises';
import { basename, extname, join } from 'node:path';

const env = process.env;
const GRAPH = env.GRAPH_URL || 'https://graph.facebook.com/v25.0';
const GITHUB = env.GITHUB_API_URL || 'https://api.github.com';
const DRY = env.FB_LIVE !== 'true';
const LATE_LIMIT_MIN = 180;
const SLOTS = [
  { slot: '13', files: ['13'] },
  { slot: '17', files: ['17'] },
  { slot: '21', files: ['21', '20'] }, // the video post moved from 20:00 to 21:00
];
const MIME = { '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.mp4': 'video/mp4' };

function cairoNow(now) {
  const parts = Object.fromEntries(
    new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Africa/Cairo', hourCycle: 'h23',
      year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit',
    }).formatToParts(now).map((p) => [p.type, p.value]),
  );
  return { date: `${parts.year}-${parts.month}-${parts.day}`, minutes: Number(parts.hour) * 60 + Number(parts.minute) };
}

async function readPost(date, names) {
  for (const name of names) {
    let raw;
    try {
      raw = await readFile(join('posts', date, 'wa', `${name}.json`), 'utf8');
    } catch (e) {
      if (e.code === 'ENOENT') continue;
      throw e;
    }
    const post = JSON.parse(raw);
    if (!post.caption?.trim()) throw new Error(`${date}/${name}: caption is empty`);
    return post;
  }
  return null;
}

async function github(method, path, body) {
  return fetch(`${GITHUB}/repos/${env.GITHUB_REPOSITORY}/${path}`, {
    method,
    headers: { authorization: `Bearer ${env.GITHUB_TOKEN}`, accept: 'application/vnd.github+json' },
    body: body && JSON.stringify(body),
  });
}

// Creating a tag that exists fails with 422, which makes this an atomic lock.
async function claim(tag) {
  const res = await github('POST', 'git/refs', { ref: `refs/tags/${tag}`, sha: env.GITHUB_SHA });
  if (res.status === 201) return true;
  const text = await res.text();
  if (res.status === 422 && /already exists/i.test(text)) return false;
  throw new Error(`Could not create tag ${tag}: ${res.status} ${text}`);
}

async function graph(path, token, form) {
  const res = await fetch(`${GRAPH}/${path}`, {
    method: form ? 'POST' : 'GET', headers: { authorization: `Bearer ${token}` }, body: form,
  });
  const data = await res.json();
  if (data.error) {
    const err = new Error(`Facebook refused the post: ${data.error.message} (code ${data.error.code})`);
    err.refused = !data.error.is_transient;
    throw err;
  }
  return data;
}

// Posting needs the Page's own token, which the system user token can read.
async function findPage() {
  const { data } = await graph('me/accounts?fields=id,name,access_token', env.FB_SYSTEM_TOKEN);
  if (data.length !== 1) {
    throw new Error(`The token must reach exactly one Page, but it reaches ${data.length}`);
  }
  return data[0];
}

async function publish(page, date, post) {
  const form = new FormData();
  if (!post.media) {
    form.set('message', post.caption);
    return graph(`${page.id}/feed`, page.access_token, form);
  }
  const file = basename(post.media);
  const type = MIME[extname(file).toLowerCase()];
  if (!type) throw Object.assign(new Error(`Unsupported media type: ${file}`), { refused: true });
  const isVideo = type.startsWith('video/');
  form.set(isVideo ? 'description' : 'message', post.caption);
  form.set('source', new Blob([await readFile(join('posts', date, file))], { type }), file);
  return graph(`${page.id}/${isVideo ? 'videos' : 'photos'}`, page.access_token, form);
}

async function main() {
  if (!DRY && !env.FB_SYSTEM_TOKEN) throw new Error('FB_LIVE is true but FB_SYSTEM_TOKEN is missing');
  if (DRY && env.FB_SYSTEM_TOKEN) console.log(`Connected to the Page: ${(await findPage()).name}`);
  const { date, minutes } = cairoNow(env.NOW ? new Date(env.NOW) : new Date());
  let failed = false;

  for (const { slot, files } of SLOTS) {
    const late = minutes - Number(slot) * 60;
    if (late < 0 || late > LATE_LIMIT_MIN) continue;
    const tag = `fb/${date}/${slot}`;
    try {
      const post = await readPost(date, files);
      if (!post) {
        console.log(`${tag}: no post file yet`);
        continue;
      }
      if (DRY) {
        console.log(`${tag}: dry run, would publish ${post.media || 'text only'}\n${post.caption}`);
        continue;
      }
      const page = await findPage();
      if (!(await claim(tag))) {
        console.log(`${tag}: already published`);
        continue;
      }
      try {
        const result = await publish(page, date, post);
        console.log(`${tag}: published, id ${result.post_id || result.id}`);
      } catch (e) {
        // Release the slot only when nothing can have been published. After a
        // timeout the post may be live, so keep the tag rather than risk a duplicate.
        if (e.refused || e.code === 'ENOENT') await github('DELETE', `git/refs/tags/${tag}`);
        throw e;
      }
    } catch (e) {
      failed = true;
      console.error(`::error::${tag}: ${e.message}`);
    }
  }
  if (failed) process.exitCode = 1;
}

await main();

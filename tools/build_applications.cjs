/* Render editable, single-column HTML/Markdown and tagged PDF application CVs.
 * Role and education facts live in resume-data.json, shared across translations.
 *
 * Usage: node tools/build_applications.cjs
 * Needs Playwright with Chrome. PLAYWRIGHT_MODULE and CHROME_PATH can point
 * to another Playwright install or browser binary.
 *
 * Keep this file formatted as normal multi-line code. CodeQL skips files that
 * look minified, and when it finds no other JavaScript the analysis fails.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = path.resolve(__dirname, '..');
const base = path.join(root, 'applications');
const data = JSON.parse(fs.readFileSync(path.join(base, 'resume-data.json'), 'utf8'));
const pw = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

const HTML_ENTITIES = {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'};

/** Escape a value for safe use as HTML text or a quoted attribute. */
const esc = (value) => String(value).replace(/[&<>"']/g, (char) => HTML_ENTITIES[char]);

const facts = data.sharedFacts;
const identity = data.identity;
const roleFact = (id) => facts.experience.find((item) => item.id === id);
const projectFact = (id) => facts.projects.find((item) => item.id === id);

// Print stylesheet shared by every language. The pieces are joined without
// separators, so the rendered HTML stays byte-for-byte the same.
const css = [
  '@page{size:A4;margin:13mm 15mm 12mm}',
  '*{box-sizing:border-box}',
  'html{color:#172c39;background:#e9eef0;font-family:Arial,"Segoe UI",sans-serif;',
  'font-size:10pt;line-height:1.34;font-variant-ligatures:none}',
  'body{max-width:210mm;margin:20px auto;background:white;padding:13mm 15mm;',
  'min-height:297mm}',
  'h1,h2,h3,p{margin:0}',
  'a{color:#174d63;text-underline-offset:2px}',
  'header{border-top:3px solid #226074;padding-top:11px}',
  'h1{font-size:30pt;line-height:1.06;letter-spacing:-1.1px;font-weight:700}',
  '.role{color:#226074;font-size:13pt;margin-top:5px;font-weight:700}',
  '.contacts{display:flex;flex-wrap:wrap;gap:3px 15px;font-size:9pt;margin:10px 0 11px;',
  'color:#345665}',
  '.contacts a{direction:ltr;unicode-bidi:isolate}',
  '.summary{font-size:10pt;line-height:1.4;margin-bottom:13px}',
  'section{margin-top:13px;break-inside:avoid}',
  'h2{font-size:11pt;text-transform:none;letter-spacing:.1px;padding:5px 0;',
  'border-top:1px solid #c7d6dd;color:#1d566d;margin-bottom:5px}',
  'h3{font-size:10pt;line-height:1.32;font-weight:700}',
  '.skill{margin:3px 0;line-height:1.35}',
  '.entry{margin-top:6px;break-inside:avoid}',
  '.entry-head{display:flex;justify-content:space-between;align-items:baseline;gap:15px}',
  '.entry-head time,.entry-head .location{flex-shrink:0;font-size:8.7pt;color:#4e6875}',
  '.entry p{margin-top:2px}',
  '.project-links{display:inline;font-size:8.8pt;font-weight:400;white-space:nowrap;',
  'margin-inline-start:8px}',
  '.entry-body{font-size:9.6pt;line-height:1.36}',
  '.experience .entry{margin-top:5px}',
  '.experience .entry-body{font-size:9.4pt}',
  '.education p,.languages p{font-size:9.7pt}',
  'footer{margin-top:14px;padding-top:7px;border-top:1px solid #c7d6dd;display:flex;',
  'justify-content:space-between;gap:15px;font-size:8pt;color:#4e6875}',
  'footer a{font-size:7.8pt;overflow-wrap:anywhere}',
  '.identity{white-space:nowrap}',
  '.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}',
  '[dir=rtl]{font-family:Arial,"Segoe UI",sans-serif;line-height:1.45}',
  '[dir=rtl] h1{letter-spacing:0;font-size:29pt}',
  '[dir=rtl] .entry-body{line-height:1.42}',
  '[dir=rtl] .contacts{gap:4px 15px}',
  '[dir=rtl] footer{direction:rtl}',
  '[dir=rtl] .project-links{font-size:9pt}',
  '@media print{html{background:#fff}',
  'body{margin:0;padding:0;min-height:0;max-width:none}',
  '.contacts a{text-decoration:none}',
  'a{color:#174d63}',
  'h2{break-after:avoid}',
  'section{break-inside:avoid}',
  '}',
].join('');

/** One titled section of the CV, for example skills or experience. */
function renderSection(cv, id, content) {
  return `<section class="${id}"><h2>${esc(cv.labels[id])}</h2>${content}</section>`;
}

function renderSkills(cv) {
  return cv.skills
    .map(([title, body]) => `<p class="skill"><strong>${esc(title)}:</strong> ${esc(body)}</p>`)
    .join('');
}

function renderProjects(cv) {
  return cv.projects
    .map((project) => {
      const fact = projectFact(project.id);
      const review = project.review
        ? ` / <a href="${project.review}">${esc(cv.labels.review)}</a>`
        : '';
      return [
        '<article class="entry">',
        `<h3><bdi dir="ltr">${esc(fact.name)}</bdi>`,
        `<span class="project-links"><a href="${fact.source}">${esc(cv.labels.source)}</a>`,
        `${review}</span></h3>`,
        `<p class="entry-body">${esc(project.body)}</p>`,
        '</article>',
      ].join('');
    })
    .join('');
}

function renderExperience(cv) {
  return cv.experience
    .map((entry) => {
      const fact = roleFact(entry.id);
      let when = '';
      if (fact.years) {
        when = `<time class="ltr">${fact.years}</time>`;
      } else if (entry.location) {
        when = `<span class="location">${esc(entry.location)}</span>`;
      }
      return [
        '<article class="entry"><div class="entry-head">',
        `<h3>${esc(entry.title)}</h3>${when}</div>`,
        `<p class="entry-body">${esc(entry.body)}</p>`,
        '</article>',
      ].join('');
    })
    .join('');
}

/** Self-contained print HTML for one CV variant and language. */
function renderHtml(lang, cv, portfolio) {
  const footerPath = lang === 'es' ? '/' : '/' + lang + '/';
  return [
    `<!doctype html><html lang="${lang}" dir="${cv.direction}">`,
    '<head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width,initial-scale=1">',
    `<title>${esc(cv.name)} | ${esc(cv.role)}</title>`,
    `<style>${css}</style></head>`,
    '<body><header>',
    `<h1>${esc(cv.name)}</h1>`,
    `<p class="role">${esc(cv.role)}</p>`,
    '<div class="contacts">',
    `<span>${esc(cv.location)}</span>`,
    `<a href="mailto:${identity.email}">${identity.email}</a>`,
    `<a href="${identity.github}">GitHub</a>`,
    `<a href="${identity.linkedin}">LinkedIn</a>`,
    `<a href="${portfolio}">${esc(cv.labels.portfolio)}</a>`,
    '</div></header>',
    `<p class="summary">${esc(cv.summary)}</p>`,
    renderSection(cv, 'skills', renderSkills(cv)),
    renderSection(cv, 'projects', renderProjects(cv)),
    renderSection(cv, 'experience', renderExperience(cv)),
    renderSection(cv, 'education', `<p>${esc(cv.education)}</p>`),
    renderSection(cv, 'languages', `<p>${esc(cv.languages)}</p>`),
    '<footer>',
    `<span class="identity">${identity.name} / ${identity.creativeIdentity}</span>`,
    `<a class="ltr" href="${portfolio}">`,
    `kevin-cv-online-20260710.kevincusnir.chatgpt.site${footerPath}</a>`,
    '</footer></body></html>',
  ].join('');
}

/** Editable Markdown for one CV variant and language. */
function renderMarkdown(cv, portfolio) {
  const contacts = [
    `${cv.location}`,
    `[${identity.email}](mailto:${identity.email})`,
    `[GitHub](${identity.github})`,
    `[LinkedIn](${identity.linkedin})`,
    `[${cv.labels.portfolio}](${portfolio})`,
  ].join(' | ');

  const projects = cv.projects.flatMap((project) => {
    const fact = projectFact(project.id);
    const review = project.review ? ` | [${cv.labels.review}](${project.review})` : '';
    return [
      `### ${fact.name}`,
      project.body,
      `[${cv.labels.source}](${fact.source})${review}`,
    ];
  });

  const experience = cv.experience.flatMap((entry) => {
    const fact = roleFact(entry.id);
    let when = '';
    if (fact.years) {
      when = ' | ' + fact.years;
    } else if (entry.location) {
      when = ' | ' + entry.location;
    }
    return [`### ${entry.title}${when}`, entry.body];
  });

  const blocks = [
    `# ${cv.name}`,
    `**${cv.role}**`,
    contacts,
    cv.summary,
    `## ${cv.labels.skills}`,
    ...cv.skills.map(([title, body]) => `- **${title}:** ${body}`),
    `## ${cv.labels.projects}`,
    ...projects,
    `## ${cv.labels.experience}`,
    ...experience,
    `## ${cv.labels.education}`,
    cv.education,
    `## ${cv.labels.languages}`,
    cv.languages,
    `${identity.name} / ${identity.creativeIdentity}`,
  ];
  return blocks.join('\n\n') + '\n';
}

/** File name, HTML, Markdown and portfolio link for one variant and language. */
function renderApplication(variant, lang, cv) {
  const file = `kevin-cusnir-${variant === 'general' ? '' : variant + '-'}${lang}`;
  let languagePath = '';
  if (lang === 'en') {
    languagePath = 'en/';
  } else if (lang === 'he') {
    languagePath = 'he/';
  }
  const portfolio = identity.portfolio + languagePath;
  const html = renderHtml(lang, cv, portfolio);
  const md = renderMarkdown(cv, portfolio);
  return {file, html, md, lang, portfolio};
}

/** Write the HTML and Markdown, print the tagged PDF and return its manifest entry. */
async function writeApplication(browser, variant, lang, cv) {
  const entry = renderApplication(variant, lang, cv);
  for (const dir of ['html', 'pdf', 'markdown']) {
    fs.mkdirSync(path.join(base, dir), {recursive: true});
  }
  fs.writeFileSync(path.join(base, 'html', entry.file + '.html'), entry.html);
  fs.writeFileSync(path.join(base, 'markdown', entry.file + '.md'), entry.md);

  const page = await browser.newPage();
  await page.setContent(entry.html);
  // This arrow function runs inside the browser page, where `document` exists.
  await page.evaluate(() => document.fonts.ready);
  const pdf = path.join(base, 'pdf', entry.file + '.pdf');
  await page.pdf({
    path: pdf,
    format: 'A4',
    printBackground: true,
    preferCSSPageSize: true,
    tagged: true,
    outline: true,
  });

  const bytes = fs.readFileSync(pdf);
  const record = {
    variant,
    lang,
    file: 'pdf/' + entry.file + '.pdf',
    html: 'html/' + entry.file + '.html',
    markdown: 'markdown/' + entry.file + '.md',
    bytes: bytes.length,
    sha256: crypto.createHash('sha256').update(bytes).digest('hex'),
    portfolio: entry.portfolio,
  };
  await page.close();
  return record;
}

async function main() {
  const browserChoice = process.env.CHROME_PATH
    ? {executablePath: process.env.CHROME_PATH}
    : {channel: 'chrome'};
  const browser = await pw.chromium.launch({...browserChoice, headless: true});
  const manifest = {version: data.version, updated: data.updated, files: []};
  try {
    for (const variant of ['general', 'support']) {
      for (const [lang, cv] of Object.entries(data[variant])) {
        manifest.files.push(await writeApplication(browser, variant, lang, cv));
      }
    }
    const manifestPath = path.join(base, 'manifest.json');
    fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + '\n');
    console.log('Rendered', manifest.files.length, 'editable application CVs and tagged PDFs.');
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});

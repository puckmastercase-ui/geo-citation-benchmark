import dns from 'node:dns/promises';
import net from 'node:net';

export const SEVEN_AI_BOTS = [
  'OAI-SearchBot',
  'GPTBot',
  'ChatGPT-User',
  'PerplexityBot',
  'ClaudeBot',
  'Googlebot',
  'Bingbot',
];

const DEFAULT_UA = 'AIBrandWatch-CrawlerAuditor/1.0 (+https://brandwatchgeo.com/en/ai-crawler-checker)';
const MAX_BODY_BYTES = 1_500_000;

function isPrivateOrReservedIp(ip) {
  if (net.isIPv4(ip)) {
    const parts = ip.split('.').map(Number);
    const [a, b] = parts;
    if (a === 0 || a === 10 || a === 127) return true;
    if (a === 169 && b === 254) return true;
    if (a === 172 && b >= 16 && b <= 31) return true;
    if (a === 192 && b === 168) return true;
    if (a === 100 && b >= 64 && b <= 127) return true;
    if (a >= 224) return true;
    return false;
  }
  if (net.isIPv6(ip)) {
    const lower = ip.toLowerCase();
    if (lower === '::1' || lower === '::') return true;
    if (lower.startsWith('fc') || lower.startsWith('fd')) return true;
    if (lower.startsWith('fe8') || lower.startsWith('fe9') || lower.startsWith('fea') || lower.startsWith('feb')) return true;
    if (lower.startsWith('ff')) return true;
    if (lower.startsWith('::ffff:')) return isPrivateOrReservedIp(lower.slice(7));
    return false;
  }
  return true;
}

export async function validatePublicUrl(rawUrl, { resolveDns = true } = {}) {
  const parsed = new URL(String(rawUrl || '').trim());
  if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') {
    throw new Error(`Unsupported protocol: ${parsed.protocol}`);
  }
  const host = parsed.hostname.toLowerCase().replace(/\.$/, '').replace(/^\[|\]$/g, '');
  if (!host || host === 'localhost' || host.endsWith('.localhost')) {
    throw new Error(`SSRF guard blocked host: ${host}`);
  }
  if (net.isIP(host)) {
    if (isPrivateOrReservedIp(host)) {
      throw new Error(`SSRF guard blocked non-public IP: ${host}`);
    }
    return parsed.href;
  }
  if (resolveDns) {
    const records = await dns.lookup(host, { all: true, verbatim: true });
    if (!records.length) throw new Error(`No DNS records for ${host}`);
    for (const rec of records) {
      if (isPrivateOrReservedIp(rec.address)) {
        throw new Error(`SSRF guard blocked resolved non-public IP for ${host}: ${rec.address}`);
      }
    }
  }
  return parsed.href;
}

function globToRegex(pattern) {
  let out = '^';
  let anchoredEnd = false;
  let pat = pattern;
  if (pat.endsWith('$')) {
    anchoredEnd = true;
    pat = pat.slice(0, -1);
  }
  for (const ch of pat) {
    if (ch === '*') out += '.*';
    else out += ch.replace(/[.+?^${}()|[\]\\]/g, '\\$&');
  }
  if (anchoredEnd) out += '$';
  return new RegExp(out);
}

/**
 * RFC 9309 robots.txt evaluator for the 7 target AI search & training bots.
 */
export function evaluateRobotsTxt(robotsText, targetPath = '/') {
  const groups = [];
  let current = null;
  let sawRuleInGroup = false;

  for (const rawLine of String(robotsText || '').split(/\r?\n/)) {
    const line = rawLine.split('#', 1)[0].trim();
    if (!line) continue;
    const colon = line.indexOf(':');
    if (colon === -1) continue;
    const field = line.slice(0, colon).trim().toLowerCase();
    const value = line.slice(colon + 1).trim();

    if (field === 'user-agent') {
      if (!current || sawRuleInGroup) {
        current = { agents: [], rules: [] };
        groups.push(current);
        sawRuleInGroup = false;
      }
      current.agents.push(value.toLowerCase());
    } else if ((field === 'allow' || field === 'disallow') && current) {
      sawRuleInGroup = true;
      if (value) {
        current.rules.push({ type: field, pattern: value, len: value.length });
      }
    }
  }

  const results = {};
  for (const bot of SEVEN_AI_BOTS) {
    const botLower = bot.toLowerCase();
    const exact = groups.filter((g) => g.agents.includes(botLower));
    const chosen = exact.length ? exact : groups.filter((g) => g.agents.includes('*'));
    let bestRule = null;
    for (const grp of chosen) {
      for (const rule of grp.rules) {
        if (!globToRegex(rule.pattern).test(targetPath)) continue;
        if (
          !bestRule ||
          rule.len > bestRule.len ||
          (rule.len === bestRule.len && rule.type === 'allow')
        ) {
          bestRule = rule;
        }
      }
    }
    results[bot] = {
      allowed: bestRule ? bestRule.type === 'allow' : true,
      matchedRule: bestRule ? `${bestRule.type}: ${bestRule.pattern}` : 'default-allow',
      groupMatched: exact.length ? bot : chosen.length ? '*' : 'none',
    };
  }
  return results;
}

/**
 * Extract 36-page empirical citation structural signals from raw HTML.
 */
export function extractHtmlSignals(html) {
  const src = String(html || '');
  const hasForm = /<form\b/i.test(src);
  const hreflangMatches = src.match(/<link[^>]+rel=["'][^"']*alternate[^"']*["'][^>]+hreflang=["']([^"']+)["']/gi) || [];

  const jsonLdTypes = new Set();
  const ldRe = /<script[^>]+type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi;
  let match;
  while ((match = ldRe.exec(src)) !== null) {
    try {
      const parsed = JSON.parse(match[1].trim());
      const stack = [parsed];
      while (stack.length) {
        const node = stack.pop();
        if (!node || typeof node !== 'object') continue;
        if (Array.isArray(node)) {
          for (const item of node) stack.push(item);
          continue;
        }
        const t = node['@type'];
        if (typeof t === 'string') jsonLdTypes.add(t);
        else if (Array.isArray(t)) for (const x of t) if (typeof x === 'string') jsonLdTypes.add(x);
        if (Array.isArray(node['@graph'])) stack.push(node['@graph']);
      }
    } catch {
      // Ignore malformed JSON-LD blocks
    }
  }

  const stripped = src
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  const staticWordCount = stripped ? stripped.split(/\s+/).length : 0;

  return {
    staticWordCount,
    hasForm,
    jsonLdTypes: [...jsonLdTypes].sort(),
    hasFaqPage: jsonLdTypes.has('FAQPage'),
    hasWebApplication: jsonLdTypes.has('WebApplication') || jsonLdTypes.has('SoftwareApplication'),
    hreflangCount: hreflangMatches.length,
    hasHreflang: hreflangMatches.length > 0,
  };
}

async function safeFetchText(url, userAgent) {
  let currentUrl = await validatePublicUrl(url, { resolveDns: true });
  for (let hops = 0; hops < 4; hops += 1) {
    const res = await fetch(currentUrl, {
      redirect: 'manual',
      headers: { 'User-Agent': userAgent || DEFAULT_UA },
      signal: AbortSignal.timeout(12_000),
    });
    if (res.status >= 300 && res.status < 400) {
      const loc = res.headers.get('location');
      if (!loc) return { ok: false, status: res.status, text: '', finalUrl: currentUrl };
      currentUrl = await validatePublicUrl(new URL(loc, currentUrl).href, { resolveDns: true });
      continue;
    }
    const buf = await res.arrayBuffer();
    if (buf.byteLength > MAX_BODY_BYTES) {
      throw new Error(`Response exceeded ${MAX_BODY_BYTES} bytes`);
    }
    const text = new TextDecoder('utf-8', { fatal: false }).decode(buf);
    return { ok: res.ok, status: res.status, text, finalUrl: currentUrl };
  }
  throw new Error('Too many redirects');
}

export async function auditUrl(rawUrl, { checkLlmsTxt = true, userAgent = DEFAULT_UA } = {}) {
  const safeUrl = await validatePublicUrl(rawUrl, { resolveDns: true });
  const parsed = new URL(safeUrl);
  const origin = parsed.origin;
  const targetPath = parsed.pathname || '/';

  const pageResp = await safeFetchText(safeUrl, userAgent);
  const robotsResp = await safeFetchText(`${origin}/robots.txt`, userAgent).catch(() => ({
    ok: false,
    status: 0,
    text: '',
  }));
  const llmsResp = checkLlmsTxt
    ? await safeFetchText(`${origin}/llms.txt`, userAgent).catch(() => ({
        ok: false,
        status: 0,
        text: '',
      }))
    : null;

  const robotsAccess = robotsResp.ok ? evaluateRobotsTxt(robotsResp.text, targetPath) : evaluateRobotsTxt('', targetPath);
  const signals = extractHtmlSignals(pageResp.text);

  const searchBotsAllowed = ['OAI-SearchBot', 'PerplexityBot', 'Googlebot', 'Bingbot'].every(
    (b) => robotsAccess[b]?.allowed,
  );
  const gate1State = !pageResp.ok ? 'Gap' : searchBotsAllowed ? 'Passed' : 'Gap';

  return {
    auditedAt: new Date().toISOString(),
    url: safeUrl,
    finalUrl: pageResp.finalUrl,
    httpStatus: pageResp.status,
    gate1DiscoverabilityState: gate1State,
    robotsTxtStatus: robotsResp.status,
    robotsAccess,
    llmsTxt: llmsResp
      ? {
          checked: true,
          url: `${origin}/llms.txt`,
          httpStatus: llmsResp.status,
          present: llmsResp.ok && llmsResp.text.trim().length > 0,
          bytes: Buffer.byteLength(llmsResp.text, 'utf8'),
        }
      : { checked: false },
    signals36Page: signals,
    methodology: 'GEO-Knowhow v1.9 four-gate three-state (no 0-100 synthetic score)',
    reference: 'https://brandwatchgeo.com/en/ai-crawler-checker',
  };
}

async function runSelfTest() {
  const sampleRobots = `
User-agent: *
Allow: /
User-agent: GPTBot
Disallow: /
User-agent: OAI-SearchBot
Allow: /
`;
  const robots = evaluateRobotsTxt(sampleRobots, '/en/guide');
  if (robots['OAI-SearchBot'].allowed !== true) throw new Error('Expected OAI-SearchBot allowed');
  if (robots['GPTBot'].allowed !== false) throw new Error('Expected GPTBot disallowed');
  if (robots['PerplexityBot'].allowed !== true) throw new Error('Expected PerplexityBot allowed');

  const sampleHtml = `<!doctype html><html lang="en"><head>
    <link rel="alternate" hreflang="en" href="https://example.com/en" />
    <link rel="alternate" hreflang="zh-CN" href="https://example.com/" />
    <script type="application/ld+json">
      {"@context":"https://schema.org","@graph":[{"@type":"WebApplication"},{"@type":"FAQPage"}]}
    </script>
  </head><body><form><input name="url"/></form><p>AI crawler readiness empirical benchmark report sample text.</p></body></html>`;
  const sig = extractHtmlSignals(sampleHtml);
  if (!sig.hasForm || !sig.hasFaqPage || !sig.hasWebApplication || !sig.hasHreflang) {
    throw new Error(`Unexpected signal parse: ${JSON.stringify(sig)}`);
  }

  let ssrfBlocked = false;
  try {
    await validatePublicUrl('http://127.0.0.1/admin', { resolveDns: false });
  } catch {
    ssrfBlocked = true;
  }
  if (!ssrfBlocked) throw new Error('SSRF guard failed to block loopback IP');

  let ssrfMetaBlocked = false;
  try {
    await validatePublicUrl('http://169.254.169.254/latest/meta-data/', { resolveDns: false });
  } catch {
    ssrfMetaBlocked = true;
  }
  if (!ssrfMetaBlocked) throw new Error('SSRF guard failed to block link-local metadata IP');

  process.stdout.write(
    JSON.stringify(
      {
        selfTest: 'PASS',
        ssrfLoopbackBlocked: ssrfBlocked,
        ssrfMetadataBlocked: ssrfMetaBlocked,
        robots,
        signals: sig,
      },
      null,
      2,
    ) + '\n',
  );
}

async function main() {
  if (process.argv.includes('--self-test')) {
    await runSelfTest();
    return;
  }
  const { Actor } = await import('apify');
  await Actor.init();
  const input = (await Actor.getInput()) || {};
  const urls = Array.isArray(input.urls) ? input.urls : [];
  const checkLlmsTxt = input.checkLlmsTxt !== false;
  const userAgent = typeof input.userAgent === 'string' && input.userAgent.trim() ? input.userAgent.trim() : DEFAULT_UA;

  for (const rawUrl of urls) {
    try {
      const record = await auditUrl(rawUrl, { checkLlmsTxt, userAgent });
      await Actor.pushData(record);
    } catch (err) {
      await Actor.pushData({
        auditedAt: new Date().toISOString(),
        url: rawUrl,
        gate1DiscoverabilityState: 'Unknown',
        error: err instanceof Error ? err.message : String(err),
      });
    }
  }
  await Actor.exit();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});

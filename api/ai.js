// AI endpoint for the AI Trade Mentor app (AI Market Read + AI Chat).
// Keeps the Anthropic API key on the server: set ANTHROPIC_API_KEY in Vercel → Settings → Environment Variables.
// Request:  POST { system?: string, messages: [{ role: 'user'|'assistant', content: string }] }
// Response: { completion: string }

const MODEL = process.env.ANTHROPIC_MODEL || 'claude-haiku-5-5';
const MAX_MESSAGES = 30;
const MAX_CHARS_PER_MESSAGE = 6000;
const MAX_SYSTEM_CHARS = 8000;

function cors(res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');
}

module.exports = async function handler(req, res) {
  cors(res);
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const apiKey = process.env.ANTHROPIC_API_KEY;
  if (!apiKey) return res.status(503).json({ error: 'AI is not configured' });

  let body = req.body;
  if (typeof body === 'string') {
    try { body = JSON.parse(body); } catch { return res.status(400).json({ error: 'Invalid JSON' }); }
  }
  const incoming = Array.isArray(body?.messages) ? body.messages : null;
  if (!incoming || incoming.length === 0) return res.status(400).json({ error: 'messages required' });

  // Accept OpenAI-style "system" messages too (the app's chat sends one), and merge them into `system`.
  let system = typeof body.system === 'string' ? body.system : '';
  const messages = [];
  for (const m of incoming.slice(-MAX_MESSAGES)) {
    if (!m || typeof m.content !== 'string') continue;
    const content = m.content.slice(0, MAX_CHARS_PER_MESSAGE);
    if (m.role === 'system') { system += (system ? '\n\n' : '') + content; continue; }
    const role = m.role === 'assistant' ? 'assistant' : 'user';
    // Anthropic requires alternating roles: merge consecutive same-role turns.
    if (messages.length && messages[messages.length - 1].role === role) {
      messages[messages.length - 1].content += '\n\n' + content;
    } else {
      messages.push({ role, content });
    }
  }
  while (messages.length && messages[0].role !== 'user') messages.shift();
  if (!messages.length) return res.status(400).json({ error: 'No user message' });

  try {
    const r = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: {
        'x-api-key': apiKey,
        'anthropic-version': '2023-06-01',
        'content-type': 'application/json',
      },
      body: JSON.stringify({
        model: MODEL,
        max_tokens: 1200,
        system: system.slice(0, MAX_SYSTEM_CHARS) || undefined,
        messages,
      }),
    });
    const data = await r.json();
    if (!r.ok) {
      console.error('Anthropic error', r.status, data?.error?.type, data?.error?.message);
      return res.status(502).json({ error: 'AI provider error' });
    }
    const completion = (data.content || [])
      .filter((b) => b.type === 'text')
      .map((b) => b.text)
      .join('\n')
      .trim();
    return res.status(200).json({ completion });
  } catch (err) {
    console.error('AI request failed', err);
    return res.status(502).json({ error: 'AI request failed' });
  }
};
